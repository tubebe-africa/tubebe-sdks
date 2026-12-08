// Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
// SPDX-License-Identifier: Apache-2.0

package signedlink

import (
	"crypto/ed25519"
	"crypto/sha256"
	"encoding/base64"
	"encoding/hex"
	"encoding/json"
	"flag"
	"os"
	"strings"
	"testing"
)

var update = flag.Bool("update", false, "rewrite testdata/vector.json")

// vector is the cross-check with the platform: the API's signer (internal/modules/authenticity) reads the same file
// and must produce the same link from the same seed, so the two message formats cannot drift apart.
type vector struct {
	Seed   string          `json:"seed_hex"`
	KID    string          `json:"kid"`
	Pack   Pack            `json:"pack"`
	Link   string          `json:"link"`
	KeySet json.RawMessage `json:"key_set"`
}

func sign(p Pack, kid string, priv ed25519.PrivateKey) string {
	link := "https://id.tubebe.africa/01/" + p.GTIN
	if p.Batch != "" {
		link += "/10/" + p.Batch
	}
	link += "/21/" + p.Serial
	sep := "?"
	if p.Expiry != "" {
		link += "?17=" + p.Expiry
		sep = "&"
	}
	return link + sep + Param + "=" + kid + "." + base64.RawURLEncoding.EncodeToString(ed25519.Sign(priv, Message(p)))
}

func TestVector(t *testing.T) {
	seed := sha256.Sum256([]byte("tubebe signed link test vector 1"))
	priv := ed25519.NewKeyFromSeed(seed[:])
	pub := priv.Public().(ed25519.PublicKey)
	h := sha256.Sum256(pub)
	kid := base64.RawURLEncoding.EncodeToString(h[:])[:8]
	p := Pack{GTIN: "09506000134352", Serial: "7Q2KX9M4TB1R", Batch: "PC12365", Expiry: "271231"}
	ks := KeySet{Object: "signing_key_set", Message: MessageVersion, Keys: []Key{{KID: kid, Alg: "Ed25519",
		PublicKey: base64.RawURLEncoding.EncodeToString(pub), GTINs: []string{p.GTIN}}}}
	ksRaw, _ := json.Marshal(ks)
	want := vector{Seed: hex.EncodeToString(seed[:]), KID: kid, Pack: p, Link: sign(p, kid, priv), KeySet: ksRaw}
	if *update {
		b, _ := json.MarshalIndent(want, "", "  ")
		if err := os.WriteFile("testdata/vector.json", append(b, '\n'), 0o644); err != nil {
			t.Fatal(err)
		}
	}
	raw, err := os.ReadFile("testdata/vector.json")
	if err != nil {
		t.Fatal(err)
	}
	var got vector
	if err := json.Unmarshal(raw, &got); err != nil {
		t.Fatal(err)
	}
	if got.Link != want.Link || got.KID != want.KID || got.Seed != want.Seed {
		t.Fatalf("testdata/vector.json is stale: run go test -run TestVector -update")
	}
}

func TestVerify(t *testing.T) {
	raw, err := os.ReadFile("testdata/vector.json")
	if err != nil {
		t.Fatal(err)
	}
	var v vector
	if err := json.Unmarshal(raw, &v); err != nil {
		t.Fatal(err)
	}
	ks, err := ParseKeySet(v.KeySet)
	if err != nil {
		t.Fatal(err)
	}
	check := func(link, state string) {
		t.Helper()
		r, err := Verify(link, ks)
		if err != nil || r.State != state {
			t.Errorf("%s: %+v %v, want %s", link, r, err, state)
		}
	}
	check(v.Link, StateValid)
	check(strings.Replace(v.Link, "17=271231", "17=291231", 1), StateInvalid)                      // expiry changed
	check(strings.Replace(v.Link, "/10/PC12365", "/10/PC12366", 1), StateInvalid)                  // batch changed
	check(strings.Replace(v.Link, "/21/7Q2KX9M4TB1R", "/21/7Q2KX9M4TB1S", 1), StateInvalid)        // a serial nobody issued
	check(strings.Replace(v.Link, "/01/09506000134352", "/01/09506000134369", 1), StateUnknownKey) // another brand's GTIN
	check(strings.Replace(v.Link, "tbs="+v.KID, "tbs=AAAAAAAA", 1), StateUnknownKey)
	check(strings.Replace(v.Link, "tbs="+v.KID+".", "tbs="+v.KID+".x", 1), StateInvalid)
	check(v.Link[:strings.Index(v.Link, "&tbs=")], StateUnsigned)
	// The same pack through another resolver and with a GTIN-13: the signature is over the pack, not the host.
	check(strings.Replace(strings.Replace(v.Link, "id.tubebe.africa", "brand.example/p", 1), "/01/0", "/01/", 1), StateValid)

	for _, bad := range []string{"", "ftp://x/01/09506000134352/21/1", "https://x/21/1", "https://x/01/0950600013435A/21/1",
		"https://x/01/09506000134352", "https://x/01/09506000134352/99/1/21/1"} {
		if _, err := Verify(bad, ks); err == nil {
			t.Errorf("%q: accepted", bad)
		}
	}
	if _, err := ParseKeySet([]byte(`{"object":"list"}`)); err == nil {
		t.Error("a list accepted as a key set")
	}
	if _, err := ParseKeySet([]byte(`{"object":"signing_key_set","message":"tubebe-signed-link/2","keys":[]}`)); err == nil {
		t.Error("a newer message version accepted")
	}
}
