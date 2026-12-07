// Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
// SPDX-License-Identifier: Apache-2.0

package verify

import (
	"crypto/rand"
	"errors"
	"fmt"

	"github.com/transparency-dev/merkle/rfc6962"
)

// Nonce is the 32-byte per-evidence salt (crypto/rand), stored with the private half and never on the log. Without
// it a leaf cannot be recomputed from public data, so a public tree reveals nothing about which evidence exists.
type Nonce [32]byte

// NewNonce draws a nonce from crypto/rand.
func NewNonce() (Nonce, error) {
	var n Nonce
	if _, err := rand.Read(n[:]); err != nil {
		return Nonce{}, fmt.Errorf("evidence: nonce: %w", err)
	}
	return n, nil
}

// DomainPrefix starts every leaf domain: a leaf of one evidence type never equals a leaf of another, whatever the
// bytes (RFC 9162 section 2.1 domain separation, extended per evidence type).
const DomainPrefix = "tubebe/evidence/"

// Domain is the leaf domain of an evidence type.
func Domain(evidenceType string) string { return DomainPrefix + evidenceType }

// ErrDomain: a domain or schema version is empty or longer than 255 bytes.
var ErrDomain = errors.New("evidence: domain and schema version are 1-255 bytes")

// Hasher is the RFC 9162 SHA-256 hasher: leaves hash as SHA-256(0x00 || data), nodes as
// SHA-256(0x01 || left || right).
var Hasher = rfc6962.DefaultHasher

// LeafPreimage is what the log hashes for one piece of evidence, before the RFC 9162 leaf prefix 0x00:
//
//	len(domain) || domain || len(schema_version) || schema_version || nonce (32 bytes) || canonical
//
// (lengths as one byte each, so no two field splits read the same). The leaf hash is SHA-256(0x00 || preimage), the
// H(0x00 || domain || ver || nonce || canonical) with unambiguous field boundaries.
func LeafPreimage(domain, schemaVersion string, nonce Nonce, canonical []byte) ([]byte, error) {
	if l := len(domain); l == 0 || l > 255 {
		return nil, ErrDomain
	}
	if l := len(schemaVersion); l == 0 || l > 255 {
		return nil, ErrDomain
	}
	p := make([]byte, 0, 2+len(domain)+len(schemaVersion)+len(nonce)+len(canonical))
	p = append(p, byte(len(domain))) // #nosec G115 -- checked to be 1-255 above
	p = append(p, domain...)
	p = append(p, byte(len(schemaVersion))) // #nosec G115 -- checked to be 1-255 above
	p = append(p, schemaVersion...)
	p = append(p, nonce[:]...)
	return append(p, canonical...), nil
}

// Leaf is the leaf hash of one piece of evidence: SHA-256(0x00 || LeafPreimage).
func Leaf(domain, schemaVersion string, nonce Nonce, canonical []byte) ([32]byte, error) {
	p, err := LeafPreimage(domain, schemaVersion, nonce, canonical)
	if err != nil {
		return [32]byte{}, err
	}
	var out [32]byte
	copy(out[:], Hasher.HashLeaf(p))
	return out, nil
}
