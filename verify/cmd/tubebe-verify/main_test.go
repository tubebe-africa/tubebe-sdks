// Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
// SPDX-License-Identifier: Apache-2.0

package main

import (
	"bytes"
	"encoding/base64"
	"fmt"
	"os"
	"path/filepath"
	"strings"
	"testing"

	"developers.tubebe.africa/sdk/verify"
)

// TestMain runs the tests over a copy of testdata in a temporary directory, with each binary fixture decoded from the
// committed .b64 text (bundle-*.cbor.b64, tsa-token.der.b64): the module holds text files only.
func TestMain(m *testing.M) {
	code, err := inDecodedTestdata(m.Run)
	if err != nil {
		fmt.Fprintln(os.Stderr, err)
		os.Exit(1)
	}
	os.Exit(code)
}

func inDecodedTestdata(run func() int) (int, error) {
	entries, err := os.ReadDir("testdata")
	if err != nil {
		return 0, err
	}
	dir, err := os.MkdirTemp("", "tubebe-verify-test")
	if err != nil {
		return 0, err
	}
	defer os.RemoveAll(dir)
	if err := os.Mkdir(filepath.Join(dir, "testdata"), 0o755); err != nil {
		return 0, err
	}
	for _, e := range entries {
		b, err := os.ReadFile(filepath.Join("testdata", e.Name()))
		if err != nil {
			return 0, err
		}
		name := e.Name()
		if strings.HasSuffix(name, ".b64") {
			if b, err = base64.StdEncoding.DecodeString(string(bytes.Join(bytes.Fields(b), nil))); err != nil {
				return 0, fmt.Errorf("testdata/%s: %w", name, err)
			}
			name = strings.TrimSuffix(name, ".b64")
		}
		if err := os.WriteFile(filepath.Join(dir, "testdata", name), b, 0o644); err != nil {
			return 0, err
		}
	}
	wd, err := os.Getwd()
	if err != nil {
		return 0, err
	}
	if err := os.Chdir(dir); err != nil {
		return 0, err
	}
	defer os.Chdir(wd)
	return run(), nil
}

func mustRead(t *testing.T, name string) []byte {
	t.Helper()
	b, err := os.ReadFile(filepath.Join("testdata", name))
	if err != nil {
		t.Fatal(err)
	}
	return b
}

// TestVerifier drives the command over the committed fixtures: bundles signed by a fixed-seed fixture log key, a
// Rekor entry and an RFC 3161 token from fixture notaries, and witness policies. The exit code is the state.
func TestVerifier(t *testing.T) {
	keys := []string{"-keys", "testdata/log-keys.json"}
	both := []string{"-rekor-key", "testdata/rekor-key.pub", "-tsa-ca", "testdata/tsa-ca.crt"}
	cases := []struct {
		args []string
		exit int
		want string
	}{
		{append([]string{"-bundle", "testdata/bundle-anchored.cbor"}, append(keys, both...)...), 0, "2 verified here, confirmed"},
		{append([]string{"-bundle", "testdata/bundle-anchored.json", "-json"}, append(keys, both...)...), 0, `"state": "confirmed"`},
		{append([]string{"-bundle", "testdata/bundle-anchored.cbor", "-rekor-key", "testdata/rekor-key.pub"}, keys...), 0, "no trust material for tsa was given"},
		{append([]string{"-bundle", "testdata/bundle-anchored.cbor", "-tsa-ca", "testdata/tsa-ca.crt"}, keys...), 0, "Tubebe evidence fixture TSA"},
		{append([]string{"-bundle", "testdata/bundle-anchored.cbor"}, keys...), 2, "capped at pending"},
		{append([]string{"-bundle", "testdata/bundle-anchored.cbor", "-rekor-key", "testdata/other-rekor-key.pub"}, keys...), 4, "FAIL anchor:rekor"},
		{append([]string{"-bundle", "testdata/bundle-anchored.cbor", "-tsa-ca", "testdata/rekor-key.pub"}, keys...), 4, "FAIL anchor:tsa"},
		{append([]string{"-bundle", "testdata/bundle-provider_confirmed.cbor"}, append(keys, both...)...), 2, "capped at pending"},
		{append([]string{"-bundle", "testdata/bundle-provider_confirmed.json", "-json"}, keys...), 2, `"state": "pending"`},
		{append([]string{"-bundle", "testdata/bundle-pending.cbor"}, keys...), 2, "pending"},
		{append([]string{"-bundle", "testdata/bundle-not_anchored.cbor"}, keys...), 3, "not_anchored"},
		{append([]string{"-bundle", "testdata/bundle-proof_invalid.cbor"}, keys...), 4, "FAIL inclusion"},
		{[]string{"-bundle", "testdata/bundle-provider_confirmed.cbor", "-keys", "testdata/other-keys.json"}, 5, "unknown_key"},
		{[]string{"-bundle", "testdata/bundle-provider_confirmed.cbor"}, 1, ""},
		{[]string{"-bundle", "testdata/missing.cbor", "-keys", "testdata/log-keys.json"}, 1, ""},
		{[]string{"-bundle", "testdata/log-keys.json", "-keys", "testdata/log-keys.json"}, 1, ""},
		{[]string{"-bundle", "testdata/bundle-provider_confirmed.cbor", "-keys", "testdata/bundle-provider_confirmed.json"}, 1, ""},
		{append([]string{"-bundle", "testdata/bundle-anchored.cbor", "-rekor-key", "testdata/missing.pub"}, keys...), 1, ""},
		{append([]string{"-bundle", "testdata/bundle-anchored.cbor", "-rekor-key", "testdata/log-keys.json"}, keys...), 1, ""},
		{append([]string{"-bundle", "testdata/bundle-anchored.cbor", "-tsa-ca", "testdata/missing.pub"}, keys...), 1, ""},
		{[]string{"-nope"}, 1, ""},
		{[]string{"-version"}, 0, "tubebe-verify " + verify.Version},
		// The witness policy.
		{append([]string{"-bundle", "testdata/bundle-witnessed.cbor", "-rekor-key", "testdata/rekor-key.pub", "-witnesses", "testdata/witnesses.json"}, keys...), 0, "cosigned by witness.fixture.test at 2026-11-16T12:00:00Z"},
		{append([]string{"-bundle", "testdata/bundle-witnessed.json", "-rekor-key", "testdata/rekor-key.pub", "-witnesses", "testdata/witnesses.json", "-json"}, keys...), 0, `"witness": "witness.fixture.test"`},
		{append([]string{"-bundle", "testdata/bundle-witnessed.cbor", "-rekor-key", "testdata/rekor-key.pub", "-witnesses", "testdata/witnesses-2of2.json"}, keys...), 2, "1 of the 2 witnesses required cosigned, so the state is capped at pending"},
		{append([]string{"-bundle", "testdata/bundle-anchored.cbor", "-rekor-key", "testdata/rekor-key.pub", "-witnesses", "testdata/witnesses.json"}, keys...), 2, "0 cosignature(s) verified against policy 1 of 1"},
		{append([]string{"-bundle", "testdata/bundle-witnessed.cbor", "-rekor-key", "testdata/rekor-key.pub"}, keys...), 0, "cosignatures not checked"},
		{append([]string{"-bundle", "testdata/bundle-witnessed.cbor", "-witnesses", "testdata/witnesses.json"}, keys...), 2, "capped at pending"},
		{append([]string{"-bundle", "testdata/bundle-witnessed.cbor", "-witnesses", "testdata/log-keys.json"}, keys...), 1, ""},
		{append([]string{"-bundle", "testdata/bundle-witnessed.cbor", "-witnesses", "testdata/missing.json"}, keys...), 1, ""},
	}
	for _, c := range cases {
		var out, errOut bytes.Buffer
		if got := run(c.args, &out, &errOut); got != c.exit {
			t.Errorf("%v: exit %d, want %d\n%s%s", c.args, got, c.exit, out.String(), errOut.String())
		}
		if c.want != "" && !strings.Contains(out.String(), c.want) {
			t.Errorf("%v: output lacks %q:\n%s", c.args, c.want, out.String())
		}
	}
	// The fixture bundles name no tenant and carry no payload.
	for _, name := range []string{"bundle-provider_confirmed.json", "bundle-anchored.json"} {
		if bytes.Contains(mustRead(t, name), []byte("org_")) || bytes.Contains(mustRead(t, name), []byte("payload\":")) {
			t.Errorf("%s leaks private data", name)
		}
	}
}

// TestLink: -link checks a signed Digital Link against saved signing keys (secure codes; package signedlink); the
// fixtures are copies of signedlink/testdata/vector.json.
func TestLink(t *testing.T) {
	raw, err := os.ReadFile("testdata/signed-link.txt")
	if err != nil {
		t.Fatal(err)
	}
	link := strings.TrimSpace(string(raw))
	keys := "testdata/signing-keys.json"
	for _, c := range []struct {
		args []string
		code int
		out  string
	}{
		{[]string{"-link", link, "-signing-keys", keys}, 0, "valid  GTIN 09506000134352"},
		{[]string{"-link", strings.Replace(link, "17=271231", "17=291231", 1), "-signing-keys", keys}, 4, "invalid"},
		{[]string{"-link", strings.Replace(link, "/01/09506000134352", "/01/09506000134369", 1), "-signing-keys", keys}, 5, "unknown_key"},
		{[]string{"-link", link[:strings.Index(link, "&tbs=")], "-signing-keys", keys}, 6, "unsigned"},
		{[]string{"-link", link, "-signing-keys", keys, "-json"}, 0, `"state": "valid"`},
		{[]string{"-link", link}, 1, ""},
		{[]string{"-link", "https://x/21/1", "-signing-keys", keys}, 1, ""},
		{[]string{"-link", link, "-signing-keys", "testdata/log-keys.json"}, 1, ""},
	} {
		var out, errb strings.Builder
		if got := run(c.args, &out, &errb); got != c.code || !strings.Contains(out.String(), c.out) {
			t.Errorf("%v: exit %d %q %q, want %d %q", c.args, got, out.String(), errb.String(), c.code, c.out)
		}
	}
}
