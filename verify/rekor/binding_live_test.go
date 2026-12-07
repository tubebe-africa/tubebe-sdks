// Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
// SPDX-License-Identifier: Apache-2.0

package rekor

import (
	"crypto/ed25519"
	"encoding/base64"
	"encoding/binary"
	"strings"
	"testing"
)

// liveBody is a canonicalised body exactly as the live Rekor v2 shard (log2025-1.rekor.sigstore.dev) answered it on
// 2026-12-07, for a throw-away note signed by an ephemeral key (the real-network smoke test's kind of entry): canonical
// JSON, every bytes field in standard base64. Before this fixture the binding check walked protobuf only and refused it
// ("the entry's body does not carry the note's SHA-512").
const liveBody = `{"apiVersion":"0.0.2","kind":"hashedrekord","spec":{"hashedRekordV002":{"data":{"algorithm":"SHA2_512","digest":"55qa6RkVhbbtdlNkwk5bxZTH5HXPH8FXSntYgTODzWARsU/6NwofBZEAXFzEjVsj5th4WndWqoHaKNm0OW38ng=="},"signature":{"content":"nN5NL/T8NxPkwJ+TqQYgg7Ik741d+vek52DogvzZsp0tsZvbDy8vwJyjC6IChABhYACVVHGIBFmCKQ49MCLmBQ==","verifier":{"keyDetails":"PKIX_ED25519_PH","publicKey":{"rawBytes":"MCowBQYDK2VwAyEAcThIdCuAERWn7WkVg7EA008Zov4zEp1uULCjflZ4GEs="}}}}}}`

func liveFixture(t *testing.T) (digest [64]byte, key ed25519.PublicKey) {
	t.Helper()
	d, err := base64.StdEncoding.DecodeString("55qa6RkVhbbtdlNkwk5bxZTH5HXPH8FXSntYgTODzWARsU/6NwofBZEAXFzEjVsj5th4WndWqoHaKNm0OW38ng==")
	if err != nil || len(d) != 64 {
		t.Fatal("digest fixture")
	}
	copy(digest[:], d)
	pkix, err := base64.StdEncoding.DecodeString("MCowBQYDK2VwAyEAcThIdCuAERWn7WkVg7EA008Zov4zEp1uULCjflZ4GEs=")
	if err != nil {
		t.Fatal(err)
	}
	return digest, ed25519.PublicKey(pkix[len(pkix)-ed25519.PublicKeySize:])
}

func TestBindingLiveJSONBody(t *testing.T) {
	digest, key := liveFixture(t)
	if err := CheckBinding(&Entry{CanonicalizedBody: []byte(liveBody)}, digest, []ed25519.PublicKey{key}); err != nil {
		t.Fatalf("the live shard's body must bind: %v", err)
	}
	// Another key: the body carries a signature, but not by a trusted log key.
	other := ed25519.NewKeyFromSeed(make([]byte, ed25519.SeedSize)).Public().(ed25519.PublicKey)
	if err := CheckBinding(&Entry{CanonicalizedBody: []byte(liveBody)}, digest, []ed25519.PublicKey{other}); err == nil {
		t.Fatal("a signature by an untrusted key must not bind")
	}
	// Another digest: the body is about another note.
	var wrong [64]byte
	copy(wrong[:], digest[:])
	wrong[0] ^= 1
	if err := CheckBinding(&Entry{CanonicalizedBody: []byte(liveBody)}, wrong, []ed25519.PublicKey{key}); err == nil {
		t.Fatal("a body without the note's digest must not bind")
	}
	// A body whose signature was altered.
	tampered := strings.Replace(liveBody, `"content":"nN5N`, `"content":"nN5M`, 1)
	if err := CheckBinding(&Entry{CanonicalizedBody: []byte(tampered)}, digest, []ed25519.PublicKey{key}); err == nil {
		t.Fatal("an altered signature must not bind")
	}
}

func TestBindingProtobufBody(t *testing.T) {
	digest, key := liveFixture(t)
	sig, _ := base64.StdEncoding.DecodeString("nN5NL/T8NxPkwJ+TqQYgg7Ik741d+vek52DogvzZsp0tsZvbDy8vwJyjC6IChABhYACVVHGIBFmCKQ49MCLmBQ==")
	pkix, _ := base64.StdEncoding.DecodeString("MCowBQYDK2VwAyEAcThIdCuAERWn7WkVg7EA008Zov4zEp1uULCjflZ4GEs=")
	if err := CheckBinding(&Entry{CanonicalizedBody: protoBody(digest[:], sig, pkix)}, digest, []ed25519.PublicKey{key}); err != nil {
		t.Fatalf("the protobuf wire form must still bind: %v", err)
	}
}

func TestBodyBytesFieldsNeverPanics(t *testing.T) {
	for _, b := range []string{"", "{", "{}", `{"a":`, `{"a":"!!!"}`, `[1,2]`, "\x0a\xff\xff", `{"a":{"b":[{"c":"AAEC"}]}}`} {
		_ = bodyBytesFields([]byte(b))
	}
}

// protoBody is the hashedrekord body in protobuf wire format (field numbers as in protobuf-specs; the scan does not
// depend on them).
func protoBody(digest, sig, pub []byte) []byte {
	bytesField := func(field int, v []byte) []byte {
		out := binary.AppendUvarint(nil, uint64(field)<<3|2) // #nosec G115 -- small constant field numbers
		out = binary.AppendUvarint(out, uint64(len(v)))
		return append(out, v...)
	}
	varintField := func(field int, v uint64) []byte {
		return binary.AppendUvarint(binary.AppendUvarint(nil, uint64(field)<<3), v) // #nosec G115 -- small constant field numbers
	}
	hash := append(varintField(1, 3), bytesField(2, digest)...)
	ver := append(bytesField(1, bytesField(1, pub)), varintField(3, 8)...)
	signature := append(bytesField(1, sig), bytesField(2, ver)...)
	entry := append(bytesField(1, hash), bytesField(2, signature)...)
	return append(append(bytesField(1, []byte("hashedrekord")), bytesField(2, []byte("0.0.2"))...), bytesField(3, bytesField(1, entry))...)
}
