// Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
// SPDX-License-Identifier: Apache-2.0

// Package rekor verifies, offline, a Sigstore Rekor v2 entry that notarised a Tubebe evidence checkpoint: the
// entry's inclusion in Rekor's own signed checkpoint (with Rekor's public key, from Sigstore's TUF signing config) and
// its binding to the Tubebe note (the SHA-512 of the note and an Ed25519ph signature over it by a trusted Tubebe log
// key). No network, no clock.
package rekor

import (
	"bytes"
	"crypto/ecdsa"
	"crypto/ed25519"
	"crypto/x509"
	"encoding/json"
	"encoding/pem"
	"errors"
	"fmt"
	"strconv"
	"strings"
	"time"

	"developers.tubebe.africa/sdk/verify"
)

// ParsePublicKey reads a PEM PKIX public key: ECDSA (any curve Go verifies) or Ed25519.
func ParsePublicKey(pemText string) (any, error) {
	block, _ := pem.Decode([]byte(pemText))
	if block == nil || block.Type != "PUBLIC KEY" {
		return nil, errors.New("rekor: the public key must be a PEM \"PUBLIC KEY\" (PKIX) block")
	}
	pub, err := x509.ParsePKIXPublicKey(block.Bytes)
	if err != nil {
		return nil, fmt.Errorf("rekor: public key: %w", err)
	}
	switch pub.(type) {
	case *ecdsa.PublicKey, ed25519.PublicKey:
		return pub, nil
	}
	return nil, fmt.Errorf("rekor: public key type %T is not ECDSA or Ed25519", pub)
}

// Entry is a TransparencyLogEntry as Rekor answers it (the fields this client reads; the raw JSON is what is stored
// and verified, so an unknown field costs nothing).
type Entry struct {
	LogIndex          int64
	LogKeyID          []byte // logId.keyId: SHA-256 of the log's PKIX public key (Sigstore's log id)
	Kind, Version     string
	IntegratedTime    int64
	InclusionProof    *InclusionProof
	HasPromise        bool
	CanonicalizedBody []byte
}

// InclusionProof is the entry's audit path to Rekor's checkpoint.
type InclusionProof struct {
	LogIndex int64
	RootHash []byte
	TreeSize int64
	Hashes   [][]byte
	Envelope string // Rekor's signed checkpoint note
}

// int64s is the protobuf-JSON int64: a decimal string, or a number.
type int64s int64

func (n *int64s) UnmarshalJSON(b []byte) error {
	s := strings.Trim(string(b), `"`)
	if s == "" || s == "null" {
		*n = 0
		return nil
	}
	v, err := strconv.ParseInt(s, 10, 64)
	if err != nil {
		return err
	}
	*n = int64s(v)
	return nil
}

type entryJSON struct {
	LogIndex int64s `json:"logIndex"`
	LogID    *struct {
		KeyID []byte `json:"keyId"`
	} `json:"logId"`
	KindVersion *struct {
		Kind    string `json:"kind"`
		Version string `json:"version"`
	} `json:"kindVersion"`
	IntegratedTime int64s `json:"integratedTime"`
	InclusionProof *struct {
		LogIndex   int64s   `json:"logIndex"`
		RootHash   []byte   `json:"rootHash"`
		TreeSize   int64s   `json:"treeSize"`
		Hashes     [][]byte `json:"hashes"`
		Checkpoint struct {
			Envelope string `json:"envelope"`
		} `json:"checkpoint"`
	} `json:"inclusionProof"`
	InclusionPromise  *json.RawMessage `json:"inclusionPromise"`
	CanonicalizedBody []byte           `json:"canonicalizedBody"`
}

// ParseEntry decodes a TransparencyLogEntry.
func ParseEntry(raw []byte) (*Entry, error) {
	var j entryJSON
	if err := json.Unmarshal(raw, &j); err != nil {
		return nil, fmt.Errorf("rekor: entry: %w", err)
	}
	e := &Entry{LogIndex: int64(j.LogIndex), IntegratedTime: int64(j.IntegratedTime), CanonicalizedBody: j.CanonicalizedBody,
		HasPromise: j.InclusionPromise != nil}
	if j.LogID != nil {
		e.LogKeyID = j.LogID.KeyID
	}
	if j.KindVersion != nil {
		e.Kind, e.Version = j.KindVersion.Kind, j.KindVersion.Version
	}
	if j.InclusionProof != nil {
		e.InclusionProof = &InclusionProof{LogIndex: int64(j.InclusionProof.LogIndex), RootHash: j.InclusionProof.RootHash,
			TreeSize: int64(j.InclusionProof.TreeSize), Hashes: j.InclusionProof.Hashes, Envelope: j.InclusionProof.Checkpoint.Envelope}
	}
	if len(e.CanonicalizedBody) == 0 {
		return nil, errors.New("rekor: entry has no canonicalizedBody")
	}
	if e.LogIndex < 0 {
		return nil, errors.New("rekor: entry has a negative log index")
	}
	return e, nil
}

// LeafHash is what Rekor hashed into its tree for this entry: RFC 6962 HashLeaf of the canonicalised body.
func (e *Entry) LeafHash() []byte { return verify.Hasher.HashLeaf(e.CanonicalizedBody) }

// OfflineVerifier checks a Rekor entry with the Rekor log's public key and the trusted Tubebe log keys (the offline
// verifier and the evidence package use it without a Provider).
type OfflineVerifier struct {
	PublicKey any // Rekor's: *ecdsa.PublicKey or ed25519.PublicKey
	// LogKeys are the trusted Tubebe log keys: the entry's signature over the digest must be by one of them. Without
	// them the binding to a note cannot be checked and VerifyAnchor with a note fails.
	LogKeys verify.KeySet
}

// NewOfflineVerifier parses the Rekor public key PEM and takes the trusted log keys.
func NewOfflineVerifier(pemText string, logKeys verify.KeySet) (*OfflineVerifier, error) {
	pub, err := ParsePublicKey(pemText)
	if err != nil {
		return nil, err
	}
	return &OfflineVerifier{PublicKey: pub, LogKeys: logKeys}, nil
}

// VerifyAnchor checks the entry JSON: inclusion in Rekor's signed checkpoint, and when checkpoint (the note) is
// given, that the body carries SHA-512 of it with an Ed25519ph signature over it by one of the trusted log keys (a
// key the body carries counts for nothing by itself). It returns a detail and Rekor's integration time.
func (v OfflineVerifier) VerifyAnchor(entryJSON []byte, checkpoint []byte) (detail string, at time.Time, err error) {
	if v.PublicKey == nil {
		return "", time.Time{}, errors.New("rekor: no public key to verify the log's checkpoint")
	}
	entry, err := ParseEntry(entryJSON)
	if err != nil {
		return "", time.Time{}, err
	}
	if entry.InclusionProof == nil {
		return "", time.Time{}, errors.New("rekor: the entry carries no inclusion proof (a promise only)")
	}
	cp, err := VerifyEntryInclusion(entry, v.PublicKey)
	if err != nil {
		return "", time.Time{}, err
	}
	if len(checkpoint) > 0 {
		allowed := make([]ed25519.PublicKey, 0, len(v.LogKeys))
		for _, k := range v.LogKeys {
			allowed = append(allowed, k)
		}
		if err := CheckBinding(entry, sha512Of(checkpoint), allowed); err != nil {
			return "", time.Time{}, fmt.Errorf("rekor: %w", err)
		}
	}
	if entry.IntegratedTime > 0 {
		at = time.Unix(entry.IntegratedTime, 0).UTC()
	}
	return fmt.Sprintf("Rekor entry %d of %s, tree size %d", entry.LogIndex, cp.Origin, cp.Size), at, nil
}

// VerifyEntryInclusion checks the entry's own inclusion proof against the checkpoint it carries, whose signature must
// verify with pub, and that the proof's root and size are the checkpoint's.
func VerifyEntryInclusion(entry *Entry, pub any) (Checkpoint, error) {
	ip := entry.InclusionProof
	if ip == nil {
		return Checkpoint{}, errors.New("rekor: no inclusion proof")
	}
	cp, err := VerifyCheckpoint([]byte(ip.Envelope), pub)
	if err != nil {
		return Checkpoint{}, err
	}
	if ip.TreeSize < 0 || uint64(ip.TreeSize) != cp.Size || !bytes.Equal(ip.RootHash, cp.Root[:]) {
		return Checkpoint{}, errors.New("rekor: the inclusion proof's tree head is not the checkpoint's")
	}
	if ip.LogIndex != entry.LogIndex {
		return Checkpoint{}, errors.New("rekor: the inclusion proof is for another index")
	}
	if err := verify.VerifyInclusion(uint64(entry.LogIndex), cp.Size, entry.LeafHash(), ip.Hashes, cp.Root[:]); err != nil { // #nosec G115 -- ParseEntry refuses a negative index
		return Checkpoint{}, fmt.Errorf("rekor: inclusion proof: %w", err)
	}
	return cp, nil
}

// CheckBinding is the answer to "is this entry about this checkpoint, by this log?": the canonicalised body (canonical
// JSON on the live shard, protobuf wire format accepted too: bodyBytesFields) must carry the 64-byte digest as a field, and a 64-byte field that verifies as an Ed25519ph
// signature over that digest by one of the allowed keys (the submitter's own at Submit; the trusted log keys offline).
// A key the body itself carries is never enough: anyone can post a digest under a key of their own. The scan is
// schema-free, so a field renumbering in protobuf-specs cannot make it pass or fail silently: the bytes are there or
// they are not.
func CheckBinding(entry *Entry, digest [64]byte, allowed []ed25519.PublicKey) error {
	if len(allowed) == 0 {
		return errors.New("no trusted log key to bind the entry to")
	}
	hasDigest := false
	var sigs [][]byte
	for _, f := range bodyBytesFields(entry.CanonicalizedBody) {
		if len(f) != 64 {
			continue
		}
		if f == string(digest[:]) {
			hasDigest = true
		} else {
			sigs = append(sigs, []byte(f))
		}
	}
	if !hasDigest {
		return errors.New("the entry's body does not carry the note's SHA-512")
	}
	for _, k := range allowed {
		for _, s := range sigs {
			if ed25519.VerifyWithOptions(k, digest[:], s, &ed25519.Options{Hash: cryptoSHA512}) == nil {
				return nil
			}
		}
	}
	return errors.New("the entry's body carries no Ed25519ph signature over the digest by a trusted log key")
}
