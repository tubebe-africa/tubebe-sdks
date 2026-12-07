// Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
// SPDX-License-Identifier: Apache-2.0

package verify

import (
	"bytes"
	"crypto/sha256"
	"encoding/json"
	"errors"
	"fmt"
	"strings"
	"time"
)

// Bundle is the proof bundle a consented reader receives and an offline verifier checks without calling Tubebe: the
// envelope and its nonce (the private half released by consent), the leaf's position and audit path, the signed
// checkpoint, the COSE receipt, and what is known about independent anchoring of that checkpoint. It carries no
// payload, no neighbouring leaf and no tenant id.
type Bundle struct {
	Version       int      `cbor:"version" json:"version"`
	Envelope      Envelope `cbor:"envelope" json:"envelope"`
	Domain        string   `cbor:"domain" json:"domain"`
	Nonce         []byte   `cbor:"nonce" json:"nonce"`
	LeafIndex     uint64   `cbor:"leaf_index" json:"leaf_index"`
	TreeSize      uint64   `cbor:"tree_size" json:"tree_size"`
	InclusionPath [][]byte `cbor:"inclusion_path" json:"inclusion_path"`
	// Checkpoint is the signed note; Receipt the COSE_Sign1 bytes.
	Checkpoint []byte `cbor:"checkpoint" json:"checkpoint"`
	Receipt    []byte `cbor:"receipt" json:"receipt"`
	// Anchors: the independent notarisations of the checkpoint, as recorded by the anchor orchestrator, each with the
	// provider's own receipt (version 2) so a verifier can check it offline against the provider's trust material.
	Anchors []AnchorEvidence `cbor:"anchors,omitempty" json:"anchors,omitempty"`
}

// BundleVersion is the version of Bundle this package writes. Version 2 adds AnchorEvidence.Evidence (the provider's
// receipt); version 1 bundles still decode and verify, with their anchors capped at pending.
const BundleVersion = 2

// AnchorEvidence is one provider's record for the checkpoint: pending until the provider confirmed inclusion.
type AnchorEvidence struct {
	Provider string `cbor:"provider" json:"provider"`
	// Status is "pending", "confirmed" or "failed".
	Status string `cbor:"status" json:"status"`
	// CheckpointHash is SHA-256 of the signed note the provider was given: the bundle's checkpoint without the witness
	// cosignature lines (LogNote), since the notaries record the log's own note.
	CheckpointHash []byte `cbor:"checkpoint_hash" json:"checkpoint_hash"`
	Reference      string `cbor:"reference,omitempty" json:"reference,omitempty"`
	At             string `cbor:"at,omitempty" json:"at,omitempty"`
	// Evidence is the provider's own receipt (version 2): for rekor the TransparencyLogEntry JSON (entry, inclusion
	// proof, Rekor's signed checkpoint), for tsa the JSON with the RFC 3161 token. Verified offline by the
	// ProviderVerifier of that provider; absent, a confirmed status is unverified and capped at pending.
	Evidence []byte `cbor:"evidence,omitempty" json:"evidence,omitempty"`
}

// ProviderVerifier checks one provider's receipt offline against that provider's trust material (Rekor's log public
// key, the TSA's CA chain). checkpoint is the bundle's signed note; the verifier derives whatever digest the provider
// recorded. It returns a one-line detail and the provider's time, or an error naming what failed.
type ProviderVerifier interface {
	VerifyAnchor(evidence []byte, checkpoint []byte) (detail string, at time.Time, err error)
}

// ProviderTrust is the verifiers by provider name ("rekor", "tsa"). A provider absent from it cannot be verified: its
// confirmed records are capped at pending.
type ProviderTrust map[string]ProviderVerifier

// State is the outcome of verifying a bundle: five distinct answers, never a bare "verified: true".
type State string

const (
	// StateNotAnchored: the proof chain verifies against a checkpoint signed by the log, and no independent anchor is
	// recorded for that checkpoint yet.
	StateNotAnchored State = "not_anchored"
	// StatePending: the proof chain verifies and anchoring was submitted, but no provider has confirmed it.
	StatePending State = "pending"
	// StateConfirmed: the proof chain verifies and at least one provider's own receipt (a Rekor inclusion proof, an
	// RFC 3161 token) verified here, against the provider trust material given to the verifier. A provider record that
	// says "confirmed" without a receipt the verifier can check is capped at pending (the verifier trusts nothing it
	// has not checked itself).
	StateConfirmed State = "confirmed"
	// StateProofInvalid: canonicalisation, leaf, inclusion proof, checkpoint signature or receipt fails.
	StateProofInvalid State = "proof_invalid"
	// StateUnknownKey: the checkpoint or receipt is signed by a key outside the trusted set; nothing can be said.
	StateUnknownKey State = "unknown_key"
)

// Check is one step of the verification and its outcome.
type Check struct {
	Name   string `json:"name"`
	OK     bool   `json:"ok"`
	Detail string `json:"detail,omitempty"`
}

// Result is the verifier's answer.
type Result struct {
	State    State  `json:"state"`
	KID      string `json:"kid,omitempty"`
	Origin   string `json:"origin,omitempty"`
	TreeSize uint64 `json:"tree_size,omitempty"`
	LeafHash []byte `json:"leaf_hash,omitempty"`
	Root     []byte `json:"root,omitempty"`
	// Cosignatures are the witness cosignatures on the checkpoint that verified against the policy's witnesses.
	Cosignatures []Cosignature `json:"cosignatures,omitempty"`
	Checks       []Check       `json:"checks"`
}

// ErrBundle: the bundle is not well-formed.
var ErrBundle = errors.New("evidence: malformed bundle")

// EncodeBundle writes a bundle as deterministic CBOR.
func EncodeBundle(b *Bundle) ([]byte, error) { return encodeCBOR(b) }

// DecodeBundle reads a bundle from CBOR or JSON (JSON when the first byte is "{").
func DecodeBundle(data []byte) (*Bundle, error) {
	var b Bundle
	trimmed := bytes.TrimLeft(data, " \t\r\n")
	if len(trimmed) > 0 && trimmed[0] == '{' {
		dec := json.NewDecoder(bytes.NewReader(trimmed))
		dec.DisallowUnknownFields()
		if err := dec.Decode(&b); err != nil {
			return nil, fmt.Errorf("%w: %v", ErrBundle, err)
		}
	} else if err := decodeCBOR(data, &b); err != nil {
		return nil, fmt.Errorf("%w: %v", ErrBundle, err)
	}
	if b.Version < 1 || b.Version > BundleVersion {
		return nil, fmt.Errorf("%w: version %d", ErrBundle, b.Version)
	}
	if b.Version == 1 {
		for _, a := range b.Anchors {
			if len(a.Evidence) > 0 {
				return nil, fmt.Errorf("%w: a version 1 bundle carries no provider evidence", ErrBundle)
			}
		}
	}
	return &b, nil
}

// Verify checks a bundle against the trusted log keys, offline and without a clock, with no provider trust material:
// the state is at most pending. VerifyWithTrust adds the providers' receipts.
func Verify(b *Bundle, keys KeySet) Result { return VerifyWithTrust(b, keys, nil) }

// VerifyWithTrust checks a bundle against the trusted log keys and the providers' trust material, offline and without
// a clock, with no witness policy. VerifyWithPolicy adds the witnesses.
func VerifyWithTrust(b *Bundle, keys KeySet, trust ProviderTrust) Result {
	return VerifyWithPolicy(b, keys, trust, nil)
}

// VerifyWithPolicy checks a bundle against the trusted log keys, the providers' trust material and the witness
// policy, offline and without a clock. The log checks run in order and stop at the first failure; the state says
// which kind of failure it was. The "witnesses" check verifies every cosignature by a policy witness (one that fails
// is proof_invalid) and counts them against k; below k the final state is capped at pending (the cap is stated), and
// with no policy the cosignatures are not checked. Then each anchor record gets a check of its own,
// "anchor:<provider>": a failed record counts for nothing, a pending one is pending, a confirmed one with a receipt
// that verifies here makes the bundle confirmed, a confirmed one without a receipt or without trust material for its
// provider stays pending (the cap is stated), and a receipt that does not verify is proof_invalid: somebody altered
// it, or the provider is not who the trust material says.
func VerifyWithPolicy(b *Bundle, keys KeySet, trust ProviderTrust, policy *WitnessPolicy) Result {
	var r Result
	fail := func(state State, name, detail string) Result {
		r.Checks = append(r.Checks, Check{Name: name, OK: false, Detail: detail})
		r.State = state
		return r
	}
	pass := func(name, detail string) { r.Checks = append(r.Checks, Check{Name: name, OK: true, Detail: detail}) }

	canonical, err := b.Envelope.Canonical()
	if err != nil {
		return fail(StateProofInvalid, "canonicalisation", err.Error())
	}
	pass("canonicalisation", fmt.Sprintf("%d canonical bytes, %s", len(canonical), CanonicalisationAlg))

	if b.Domain != Domain(b.Envelope.EvidenceType) || len(b.Nonce) != 32 {
		return fail(StateProofInvalid, "leaf", "domain must be "+Domain(b.Envelope.EvidenceType)+" and the nonce 32 bytes")
	}
	var nonce Nonce
	copy(nonce[:], b.Nonce)
	leaf, err := Leaf(b.Domain, b.Envelope.SchemaVersion, nonce, canonical)
	if err != nil {
		return fail(StateProofInvalid, "leaf", err.Error())
	}
	r.LeafHash = leaf[:]
	pass("leaf", "SHA-256(0x00 || domain || schema_version || nonce || canonical)")

	cp, kid, err := OpenCheckpoint(b.Checkpoint, keys)
	if errors.Is(err, ErrUnknownKey) {
		return fail(StateUnknownKey, "checkpoint", err.Error())
	}
	if err != nil {
		return fail(StateProofInvalid, "checkpoint", err.Error())
	}
	r.KID, r.Origin, r.TreeSize, r.Root = kid, cp.Origin, cp.Size, cp.Root[:]
	if Origin(envOfKID(kid)) != cp.Origin {
		return fail(StateProofInvalid, "checkpoint", fmt.Sprintf("origin %s is not the environment of key %s", cp.Origin, kid))
	}
	pass("checkpoint", fmt.Sprintf("origin %s, size %d, signed by %s", cp.Origin, cp.Size, kid))

	witnessCap := ""
	if policy == nil {
		pass("witnesses", "no witness policy given; cosignatures not checked")
	} else {
		cs, err := policy.Cosignatures(b.Checkpoint)
		if err != nil {
			return fail(StateProofInvalid, "witnesses", err.Error())
		}
		r.Cosignatures = cs
		names := make([]string, len(cs))
		for i, c := range cs {
			names[i] = c.Witness + " at " + c.Time.UTC().Format(time.RFC3339)
		}
		detail := fmt.Sprintf("%d cosignature(s) verified against policy %s", len(cs), policy.String())
		if len(cs) > 0 {
			detail += ": " + strings.Join(names, ", ")
		}
		if !policy.Met(cs) {
			witnessCap = fmt.Sprintf("%d of the %d witnesses required cosigned", len(cs), policy.K)
			detail += "; below the policy, so the state is capped at pending"
		}
		pass("witnesses", detail)
	}

	if b.TreeSize != cp.Size {
		return fail(StateProofInvalid, "inclusion", fmt.Sprintf("bundle tree size %d, checkpoint %d", b.TreeSize, cp.Size))
	}
	if err := VerifyInclusion(b.LeafIndex, cp.Size, leaf[:], b.InclusionPath, cp.Root[:]); err != nil {
		return fail(StateProofInvalid, "inclusion", err.Error())
	}
	pass("inclusion", fmt.Sprintf("leaf %d of %d reaches the checkpoint root", b.LeafIndex, cp.Size))

	rc, err := VerifyReceipt(b.Receipt, leaf[:], keys)
	if errors.Is(err, ErrUnknownKey) {
		return fail(StateUnknownKey, "receipt", err.Error())
	}
	if err != nil {
		return fail(StateProofInvalid, "receipt", err.Error())
	}
	if !bytes.Equal(rc.Root, cp.Root[:]) || rc.Inclusion.TreeSize != cp.Size || rc.Inclusion.LeafIndex != b.LeafIndex {
		return fail(StateProofInvalid, "receipt", "the receipt's tree head is not the checkpoint's")
	}
	if envOfKID(rc.KID) != envOfKID(kid) {
		return fail(StateProofInvalid, "receipt", "the receipt's key "+rc.KID+" is not of the checkpoint's environment")
	}
	pass("receipt", "RFC 9942 COSE_Sign1 (RFC9162_SHA256) signed by "+rc.KID)

	// The notaries were given the log's own note, before any witness cosigned it (witnesses may cosign later, and their
	// lines are appended): anchors are checked against that note, never against the cosigned one the bundle carries.
	logNote, err := LogNote(b.Checkpoint)
	if err != nil {
		return fail(StateProofInvalid, "anchors", "the checkpoint's signature block: "+err.Error())
	}
	cpHash := sha256.Sum256(logNote)
	state := StateNotAnchored
	unverified, verified := 0, 0
	for _, a := range b.Anchors {
		name := "anchor:" + a.Provider
		if !bytes.Equal(a.CheckpointHash, cpHash[:]) {
			return fail(StateProofInvalid, name, "names a different checkpoint")
		}
		switch a.Status {
		case "failed":
			pass(name, "failed at the provider; not counted")
		case "pending":
			if state == StateNotAnchored {
				state = StatePending // never back from confirmed: a verified receipt stands whatever another provider says
			}
			pass(name, "pending at the provider; nothing to verify")
		case "confirmed":
			if state == StateNotAnchored {
				state = StatePending
			}
			if len(a.Evidence) == 0 {
				unverified++
				pass(name, "the provider reports confirmed; the bundle carries no receipt to verify")
				continue
			}
			v, ok := trust[a.Provider]
			if !ok || v == nil {
				unverified++
				pass(name, "the provider reports confirmed; no trust material for "+a.Provider+" was given, so its receipt is unverified")
				continue
			}
			detail, at, err := v.VerifyAnchor(a.Evidence, logNote)
			if err != nil {
				return fail(StateProofInvalid, name, "the provider's receipt does not verify: "+err.Error())
			}
			verified++
			state = StateConfirmed
			if !at.IsZero() {
				detail += " at " + at.UTC().Format(time.RFC3339)
			}
			pass(name, "verified offline: "+detail)
		default:
			return fail(StateProofInvalid, name, "unknown status "+a.Status)
		}
	}
	if witnessCap != "" && state == StateConfirmed {
		state = StatePending
	}
	detail := fmt.Sprintf("%d anchor records, %d verified here, %s", len(b.Anchors), verified, state)
	if unverified > 0 && verified == 0 {
		detail += fmt.Sprintf("; %d provider(s) report confirmed, unverified here, so the state is capped at pending", unverified)
	}
	if witnessCap != "" && verified > 0 {
		detail += "; " + witnessCap + ", so the state is capped at pending"
	}
	pass("anchors", detail)
	r.State = state
	return r
}

// envOfKID is the environment a key id's prefix names ("sandbox" or "production"; "" for neither).
func envOfKID(kid string) string {
	switch {
	case strings.HasPrefix(kid, "prd-"):
		return "production"
	case strings.HasPrefix(kid, "sbx-"):
		return "sandbox"
	}
	return ""
}
