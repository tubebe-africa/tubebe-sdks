// Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
// SPDX-License-Identifier: Apache-2.0

package rekor

import (
	"bytes"
	"crypto"
	"crypto/ecdsa"
	"crypto/ed25519"
	"crypto/sha256"
	"crypto/sha512"
	"encoding/base64"
	"errors"
	"fmt"
	"strconv"
	"strings"
)

const cryptoSHA512 = crypto.SHA512

func sha512Of(b []byte) [64]byte { return sha512.Sum512(b) }

// Checkpoint is a Rekor tree head: origin (for Sigstore's logs "<host> - <tree id>"), size and root.
type Checkpoint struct {
	Origin string
	Size   uint64
	Root   [32]byte
}

// VerifyCheckpoint reads a C2SP signed note as Rekor publishes it and verifies one of its signature lines with pub:
// ECDSA (ASN.1 DER over SHA-256 of the body, the form Sigstore's logs sign) or Ed25519 (over the body). Extension
// lines after the three of the tlog-checkpoint body are allowed; signature lines of other signers (witnesses) are
// ignored. The four-byte key hint before each signature is not relied on: the signature is checked against the
// configured key whatever the hint says, so a log whose hint convention differs still verifies, and a wrong key
// never does.
func VerifyCheckpoint(note []byte, pub any) (Checkpoint, error) {
	body, sigs, ok := bytes.Cut(note, []byte("\n\n"))
	if !ok {
		return Checkpoint{}, errors.New("rekor: checkpoint has no signature block")
	}
	body = append(body, '\n')
	lines := strings.Split(strings.TrimSuffix(string(body), "\n"), "\n")
	if len(lines) < 3 {
		return Checkpoint{}, errors.New("rekor: checkpoint body is origin, size and root")
	}
	size, err := strconv.ParseUint(lines[1], 10, 63)
	if err != nil {
		return Checkpoint{}, errors.New("rekor: checkpoint size")
	}
	root, err := base64.StdEncoding.DecodeString(lines[2])
	if err != nil || len(root) != 32 {
		return Checkpoint{}, errors.New("rekor: checkpoint root")
	}
	cp := Checkpoint{Origin: lines[0], Size: size}
	copy(cp.Root[:], root)
	seen := 0
	for _, line := range strings.Split(strings.TrimSuffix(string(sigs), "\n"), "\n") {
		if !strings.HasPrefix(line, "— ") {
			return Checkpoint{}, errors.New("rekor: checkpoint signature line")
		}
		_, enc, ok := strings.Cut(strings.TrimPrefix(line, "— "), " ")
		if !ok {
			return Checkpoint{}, errors.New("rekor: checkpoint signature line")
		}
		raw, err := base64.StdEncoding.DecodeString(enc)
		if err != nil || len(raw) <= 4 {
			return Checkpoint{}, errors.New("rekor: checkpoint signature")
		}
		seen++
		if verifyNote(pub, body, raw[4:]) {
			return cp, nil
		}
	}
	if seen == 0 {
		return Checkpoint{}, errors.New("rekor: checkpoint has no signature")
	}
	return Checkpoint{}, fmt.Errorf("rekor: no signature of the checkpoint verifies with the configured log key (%d signature lines)", seen)
}

func verifyNote(pub any, body, sig []byte) bool {
	switch k := pub.(type) {
	case *ecdsa.PublicKey:
		h := sha256.Sum256(body)
		return ecdsa.VerifyASN1(k, h[:], sig)
	case ed25519.PublicKey:
		return len(sig) == ed25519.SignatureSize && ed25519.Verify(k, body, sig)
	}
	return false
}
