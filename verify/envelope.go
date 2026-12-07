// Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
// SPDX-License-Identifier: Apache-2.0

// Package verify is Tubebe's evidence model and its offline verifier (the format is in SPEC.md): a versioned envelope
// with a canonical and a private half, RFC 8949 Core Deterministic CBOR canonicalisation, a salted, domain-separated leaf, an RFC 9162 Merkle
// log with inclusion and consistency proofs, a checkpoint signed as a C2SP signed note, an RFC 9942 COSE receipt, and
// the proof bundle an offline verifier checks without a network.
//
// What is never in the canonical bytes: the payload, GTIN, serial, lot, personal data, documents,
// locations, the tenant id and the per-evidence nonce. The Envelope type has no field for any of them; the nonce and the
// tenant are kept off the log by the issuer. A leaf therefore commits to an opaque record and can be recomputed
// only by someone holding the nonce, which a consented proof bundle releases.
package verify

import (
	"bytes"
	"errors"
	"fmt"
	"regexp"
	"strings"
	"time"

	"github.com/fxamacker/cbor/v2"
)

// The versioning of the canonical form. A change to the field list or the encoding is a new SchemaVersion; a verifier
// refuses an envelope whose algorithms it does not know rather than guessing.
const (
	SchemaVersion       = "1"
	CanonicalisationAlg = "cbor/rfc8949-core-deterministic"
	HashAlg             = "sha-256"
	// IDPrefix is the evidence id prefix (an opaque ULID, never derived from a GTIN or serial).
	IDPrefix = "evd"
)

// Envelope is the canonical half of one piece of evidence: references and classes, never values. Every field is
// encoded; optional references are omitted when empty, so the same facts always give the same bytes.
type Envelope struct {
	SchemaVersion       string `cbor:"schema_version" json:"schema_version"`
	EvidenceType        string `cbor:"evidence_type" json:"evidence_type"`
	CanonicalisationAlg string `cbor:"canonicalisation_alg" json:"canonicalisation_alg"`
	HashAlg             string `cbor:"hash_alg" json:"hash_alg"`
	EvidenceID          string `cbor:"evidence_id" json:"evidence_id"`
	SourceEventID       string `cbor:"source_event_id,omitempty" json:"source_event_id,omitempty"`
	// EventTime and ReceivedTime are RFC 3339 UTC strings ("Z"); ReceivedTime is the server clock.
	EventTime    string `cbor:"event_time" json:"event_time"`
	ReceivedTime string `cbor:"received_time" json:"received_time"`
	// PayloadDigest is the SHA-256 of the stored domain record (for an EPCIS event, the CBV 2.0 pre-hash). The payload
	// itself is never here.
	PayloadDigest []byte `cbor:"payload_digest" json:"payload_digest"`
	// Opaque references: the mapping to identities is private.
	ActorRef         string `cbor:"actor_ref,omitempty" json:"actor_ref,omitempty"`
	OrgRef           string `cbor:"org_ref,omitempty" json:"org_ref,omitempty"`
	DeviceRef        string `cbor:"device_ref,omitempty" json:"device_ref,omitempty"`
	KeyID            string `cbor:"key_id,omitempty" json:"key_id,omitempty"`
	SignatureRef     string `cbor:"signature_ref,omitempty" json:"signature_ref,omitempty"`
	PriorEvidenceRef string `cbor:"prior_evidence_ref,omitempty" json:"prior_evidence_ref,omitempty"`
	// Classes, not values. Anchoring never raises ProvenanceConfidenceClass.
	EvidenceClass             string `cbor:"evidence_class" json:"evidence_class"`
	ProvenanceConfidenceClass string `cbor:"provenance_confidence_class" json:"provenance_confidence_class"`
	RetentionClass            string `cbor:"retention_class" json:"retention_class"`
	ConsentPurpose            string `cbor:"consent_purpose" json:"consent_purpose"`
}

var (
	// ErrInvalid: the envelope breaks a rule of the canonical form.
	ErrInvalid = errors.New("evidence: invalid envelope")
	// ErrNotCanonical: the bytes are not the Core Deterministic encoding of the envelope they decode to.
	ErrNotCanonical = errors.New("evidence: bytes are not canonical")

	typeRe  = regexp.MustCompile(`^[a-z][a-z0-9_.]{1,60}$`)
	refRe   = regexp.MustCompile(`^[A-Za-z0-9_.:/-]{1,120}$`)
	digitRe = regexp.MustCompile(`^[0-9]+$`)
	classRe = regexp.MustCompile(`^[a-z][a-z0-9_]{0,40}$`)
	// idRe is an evidence id: the prefix, an underscore and a ULID in Crockford base 32.
	idRe = regexp.MustCompile(`^evd_[0-9A-HJKMNP-TV-Z]{26}$`)
)

var encMode, decMode = func() (cbor.EncMode, cbor.DecMode) {
	em, err := cbor.CoreDetEncOptions().EncMode()
	if err != nil {
		panic(err)
	}
	dm, err := cbor.DecOptions{DupMapKey: cbor.DupMapKeyEnforcedAPF, IndefLength: cbor.IndefLengthForbidden,
		TagsMd: cbor.TagsForbidden, ExtraReturnErrors: cbor.ExtraDecErrorUnknownField}.DecMode()
	if err != nil {
		panic(err)
	}
	return em, dm
}()

// Validate checks the rules of schema version 1. A reference made only of digits is refused: a GTIN, a serial or a
// lot code is a value, never a reference.
func (e *Envelope) Validate() error {
	fail := func(f, why string) error { return fmt.Errorf("%w: %s %s", ErrInvalid, f, why) }
	if e.SchemaVersion != SchemaVersion {
		return fail("schema_version", "must be "+SchemaVersion)
	}
	if e.CanonicalisationAlg != CanonicalisationAlg || e.HashAlg != HashAlg {
		return fail("canonicalisation_alg/hash_alg", "must be "+CanonicalisationAlg+" and "+HashAlg)
	}
	if !typeRe.MatchString(e.EvidenceType) {
		return fail("evidence_type", "is lowercase letters, digits, dots and underscores (2-61 characters)")
	}
	if !idRe.MatchString(e.EvidenceID) {
		return fail("evidence_id", "is "+IDPrefix+"_<ULID>")
	}
	for _, t := range []struct{ f, v string }{{"event_time", e.EventTime}, {"received_time", e.ReceivedTime}} {
		if err := checkTime(t.v); err != nil {
			return fail(t.f, err.Error())
		}
	}
	if len(e.PayloadDigest) != 32 {
		return fail("payload_digest", "is 32 bytes (SHA-256)")
	}
	for _, r := range []struct{ f, v string }{{"source_event_id", e.SourceEventID}, {"actor_ref", e.ActorRef}, {"org_ref", e.OrgRef},
		{"device_ref", e.DeviceRef}, {"key_id", e.KeyID}, {"signature_ref", e.SignatureRef}, {"prior_evidence_ref", e.PriorEvidenceRef}} {
		if r.v == "" {
			continue
		}
		if !refRe.MatchString(r.v) || digitRe.MatchString(r.v) {
			return fail(r.f, "is an opaque reference (1-120 characters, never digits alone)")
		}
	}
	for _, c := range []struct{ f, v string }{{"evidence_class", e.EvidenceClass}, {"provenance_confidence_class", e.ProvenanceConfidenceClass},
		{"retention_class", e.RetentionClass}, {"consent_purpose", e.ConsentPurpose}} {
		if !classRe.MatchString(c.v) {
			return fail(c.f, "is a class name (lowercase, 1-41 characters)")
		}
	}
	return nil
}

func checkTime(s string) error {
	if !strings.HasSuffix(s, "Z") {
		return errors.New("is RFC 3339 in UTC, ending in Z")
	}
	t, err := time.Parse(time.RFC3339Nano, s)
	if err != nil {
		return errors.New("is RFC 3339 in UTC, ending in Z")
	}
	if t.UTC().Format(time.RFC3339Nano) != s {
		return errors.New("is RFC 3339 in UTC in its shortest form (no trailing zeros in the fraction)")
	}
	return nil
}

// Canonical returns the RFC 8949 Core Deterministic CBOR encoding of a valid envelope: definite lengths, keys sorted
// bytewise, no tags, no floats. The same facts always encode to the same bytes.
func (e *Envelope) Canonical() ([]byte, error) {
	if err := e.Validate(); err != nil {
		return nil, err
	}
	return encMode.Marshal(e)
}

// Decode reads canonical bytes back into an envelope and refuses bytes that are not exactly the canonical encoding of
// what they decode to (ErrNotCanonical), or that decode to an invalid envelope.
func Decode(canonical []byte) (*Envelope, error) {
	var e Envelope
	if err := decMode.Unmarshal(canonical, &e); err != nil {
		return nil, fmt.Errorf("%w: %v", ErrNotCanonical, err)
	}
	again, err := e.Canonical()
	if err != nil {
		return nil, err
	}
	if !bytes.Equal(again, canonical) {
		return nil, ErrNotCanonical
	}
	return &e, nil
}
