// Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
// SPDX-License-Identifier: Apache-2.0

package verify

import (
	"bytes"
	"crypto/ed25519"
	"encoding/base64"
	"encoding/json"
	"errors"
	"fmt"
	"regexp"
	"strconv"
	"strings"
)

// A checkpoint is the signed tree head of the log (C2SP tlog-checkpoint: origin line, size line, base64 root), carried
// as a C2SP signed note: the body, a blank line, then one signature line per signer, "— <name> <base64(key hash ||
// signature)>", where the key hash is the first four bytes of SHA-256(name || "\n" || 0x01 || public key) and 0x01 is
// the Ed25519 algorithm byte. The format is the one Sigstore Rekor, Go's sum database and the transparency-dev
// witnesses read, so a witness can cosign a Tubebe checkpoint unchanged.
//
// The log key is Ed25519; its id is prefixed "sbx-" or "prd-" for its environment, so a sandbox checkpoint never
// verifies against the production key set.

// OriginPrefix starts the origin line of every Tubebe checkpoint; Origin adds the environment.
const OriginPrefix = "tubebe.africa/evidence-log/"

// Origin is the checkpoint origin of an environment ("sandbox" or "production").
func Origin(env string) string { return OriginPrefix + env }

var (
	// ErrUnknownKey: the note is signed by a key that is not in the trusted set (the key hash matches no key).
	ErrUnknownKey = errors.New("evidence: checkpoint signed by an unknown key")
	// ErrBadSignature: a signature by a trusted key does not verify.
	ErrBadSignature = errors.New("evidence: signature does not verify")
	// ErrMalformed: the bytes are not a checkpoint note.
	ErrMalformed = errors.New("evidence: malformed checkpoint")

	kidRe    = regexp.MustCompile(`^(sbx|prd)-[a-z0-9-]{1,40}$`)
	originRe = regexp.MustCompile(`^[a-z0-9.-]+(/[a-z0-9._-]+)+$`)
)

// Checkpoint is a tree head: the log's origin, its size and the root of its first Size leaves.
type Checkpoint struct {
	Origin string
	Size   uint64
	Root   [32]byte
}

// Marshal is the checkpoint body (tlog-checkpoint): three lines, each newline-terminated.
func (c Checkpoint) Marshal() []byte {
	return []byte(c.Origin + "\n" + strconv.FormatUint(c.Size, 10) + "\n" + base64.StdEncoding.EncodeToString(c.Root[:]) + "\n")
}

// ParseCheckpointBody reads the three lines of a checkpoint body (no extension lines are accepted in version 1).
func ParseCheckpointBody(body []byte) (Checkpoint, error) {
	lines := strings.Split(strings.TrimSuffix(string(body), "\n"), "\n")
	if len(lines) != 3 || !bytes.HasSuffix(body, []byte("\n")) {
		return Checkpoint{}, fmt.Errorf("%w: body is origin, size and root lines", ErrMalformed)
	}
	c := Checkpoint{Origin: lines[0]}
	if !originRe.MatchString(c.Origin) {
		return Checkpoint{}, fmt.Errorf("%w: origin", ErrMalformed)
	}
	size, err := strconv.ParseUint(lines[1], 10, 63)
	if err != nil || strconv.FormatUint(size, 10) != lines[1] {
		return Checkpoint{}, fmt.Errorf("%w: size", ErrMalformed)
	}
	c.Size = size
	root, err := base64.StdEncoding.DecodeString(lines[2])
	if err != nil || len(root) != 32 {
		return Checkpoint{}, fmt.Errorf("%w: root", ErrMalformed)
	}
	copy(c.Root[:], root)
	return c, nil
}

// NoteKeyHash is the four-byte key hint of an Ed25519 signature line on a C2SP signed note:
// SHA-256(name || newline || 0x01 || public key)[:4]. An issuer uses it to sign; OpenCheckpoint to find the key.
func NoteKeyHash(name string, pub ed25519.PublicKey) []byte { return keyHashAlg(name, algEd25519, pub) }

func keyHash(name string, pub ed25519.PublicKey) []byte { return NoteKeyHash(name, pub) }

// ValidKeyID reports whether kid is a log key id: "sbx-" (sandbox) or "prd-" (production), then 1 to 40 lowercase
// letters, digits and hyphens.
func ValidKeyID(kid string) bool { return kidRe.MatchString(kid) }

// JWK is a published log key (RFC 8037 OKP Ed25519 JSON Web Key) as Tubebe's key register lists it.
type JWK struct {
	Kty       string `json:"kty"`
	Crv       string `json:"crv"`
	X         string `json:"x"`
	Kid       string `json:"kid"`
	Use       string `json:"use"`
	Alg       string `json:"alg"`
	NotBefore string `json:"not_before,omitempty"`
	NotAfter  string `json:"not_after,omitempty"`
	Revoked   bool   `json:"revoked,omitempty"`
}

// KeySet is the trusted public keys by key id: the active key and the published earlier ones.
type KeySet map[string]ed25519.PublicKey

// ParseKeySet reads a JSON array of OKP Ed25519 JWKs ({kid, x, ...}, as certsign publishes them). A revoked key is
// skipped, not trusted: a note or receipt it signed then answers ErrUnknownKey.
func ParseKeySet(spec []byte) (KeySet, error) {
	var in []JWK
	if err := json.Unmarshal(spec, &in); err != nil {
		return nil, fmt.Errorf("evidence: key set: %w", err)
	}
	ks := KeySet{}
	for _, j := range in {
		if j.Revoked {
			continue
		}
		if j.Kty != "OKP" || j.Crv != "Ed25519" || !kidRe.MatchString(j.Kid) {
			return nil, fmt.Errorf("evidence: key set: %q is not an OKP Ed25519 key with a sbx-/prd- kid", j.Kid)
		}
		x, err := base64.RawURLEncoding.DecodeString(j.X)
		if err != nil || len(x) != ed25519.PublicKeySize {
			return nil, fmt.Errorf("evidence: key set: %q has no 32-byte x", j.Kid)
		}
		ks[j.Kid] = ed25519.PublicKey(x)
	}
	return ks, nil
}

// OpenCheckpoint verifies a signed note against the trusted keys and returns the checkpoint and the signing key id.
// A note whose every signature is by a key outside the set is ErrUnknownKey; a signature by a trusted key that fails
// is ErrBadSignature. Signature lines of other signers (witness cosignatures, cosign.go) are ignored here: the
// WitnessPolicy checks them.
func OpenCheckpoint(note []byte, keys KeySet) (Checkpoint, string, error) {
	body, lines, err := splitNote(note)
	if err != nil {
		return Checkpoint{}, "", err
	}
	c, err := ParseCheckpointBody(body)
	if err != nil {
		return Checkpoint{}, "", err
	}
	var seen bool
	for _, line := range lines {
		name, raw, err := parseSignatureLine(line)
		if err != nil {
			return Checkpoint{}, "", err
		}
		seen = true
		pub, ok := keys[name]
		if !ok || !bytes.Equal(raw[:4], keyHash(name, pub)) {
			continue
		}
		if len(raw) != 4+ed25519.SignatureSize {
			return Checkpoint{}, "", fmt.Errorf("%w: signature", ErrMalformed)
		}
		if !ed25519.Verify(pub, body, raw[4:]) {
			return Checkpoint{}, "", ErrBadSignature
		}
		return c, name, nil
	}
	if !seen {
		return Checkpoint{}, "", fmt.Errorf("%w: no signature", ErrMalformed)
	}
	return Checkpoint{}, "", ErrUnknownKey
}
