// Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
// SPDX-License-Identifier: Apache-2.0

// Package signedlink checks a brand's signed Digital Link offline. A brand on Tubebe can print, on each pack that
// carries a secure code, a GS1 Digital Link with one extra query parameter, tbs=<key id>.<signature>: an Ed25519
// signature by the brand's own key over the pack's GTIN, serial, batch and expiry. With the brands' public keys
// saved beforehand (the brands' signing keys are available to authenticated partners when signed codes are switched
// on), Verify answers with no network access:
//
//   - valid:       the brand's key signed exactly this GTIN, serial, batch and expiry
//   - invalid:     the signature does not match (a serial nobody issued, or a batch or expiry changed)
//   - unknown_key: no synced key of that id may sign this GTIN (sync again; if it persists, treat as invalid)
//   - unsigned:    the link carries no signature
//
// An exact copy of a real pack's code is still valid here: only the online reveal of the pack's hidden secure code
// tells a copy from the original. tbs is a Tubebe parameter, not the GS1 Digital Signature (AI 8030).
package signedlink

import (
	"crypto/ed25519"
	"encoding/base64"
	"encoding/json"
	"errors"
	"fmt"
	"net/url"
	"slices"
	"strings"
	"time"
)

// Param is the Digital Link query parameter that carries the signature.
const Param = "tbs"

// MessageVersion opens every signed message.
const MessageVersion = "tubebe-signed-link/1"

// States of a check.
const (
	StateValid      = "valid"
	StateInvalid    = "invalid"
	StateUnknownKey = "unknown_key"
	StateUnsigned   = "unsigned"
)

// Key is one brand key of the key set.
type Key struct {
	KID       string     `json:"kid"`
	Alg       string     `json:"alg"`
	PublicKey string     `json:"public_key"` // base64url, 32 bytes
	GTINs     []string   `json:"gtins"`      // the GTIN-14s this key may sign
	CreatedAt time.Time  `json:"created_at"`
	RetiredAt *time.Time `json:"retired_at"` // a retired key still checks the packs it signed
}

// KeySet is the brands' signing-key set (object signing_key_set) as Tubebe gives it.
type KeySet struct {
	Object  string `json:"object"`
	Message string `json:"message"`
	Keys    []Key  `json:"keys"`
}

// ParseKeySet reads a saved key set.
func ParseKeySet(raw []byte) (*KeySet, error) {
	var ks KeySet
	if err := json.Unmarshal(raw, &ks); err != nil {
		return nil, fmt.Errorf("signing keys: %w", err)
	}
	if ks.Object != "signing_key_set" {
		return nil, errors.New(`signing keys: not a signing_key_set (save the key set Tubebe gives you)`)
	}
	if ks.Message != MessageVersion {
		return nil, fmt.Errorf("signing keys: message %q, this verifier reads %s", ks.Message, MessageVersion)
	}
	return &ks, nil
}

// Pack is what a Digital Link says about the pack.
type Pack struct {
	GTIN   string `json:"gtin"`
	Serial string `json:"serial"`
	Batch  string `json:"batch,omitempty"`
	Expiry string `json:"expiry,omitempty"` // YYMMDD, as in the link's 17 attribute
}

// Result is the answer of Verify.
type Result struct {
	State  string `json:"state"`
	KID    string `json:"kid,omitempty"`
	Pack   Pack   `json:"pack"`
	Detail string `json:"detail,omitempty"`
}

// Message is the exact byte string the brand signs: the version, then GTIN-14, serial, batch and expiry, each on its
// own line, absent ones empty.
func Message(p Pack) []byte {
	return []byte(MessageVersion + "\n" + p.GTIN + "\n" + p.Serial + "\n" + p.Batch + "\n" + p.Expiry)
}

// Verify checks a scanned Digital Link against the synced keys. An error means the link itself is not a Digital Link
// with a GTIN and a serial.
func Verify(link string, ks *KeySet) (Result, error) {
	p, tbs, err := Parse(link)
	if err != nil {
		return Result{}, err
	}
	r := Result{Pack: p}
	if tbs == "" {
		r.State = StateUnsigned
		return r, nil
	}
	kid, s, found := strings.Cut(tbs, ".")
	sig, derr := base64.RawURLEncoding.DecodeString(s)
	if !found || len(kid) != 8 || derr != nil || len(sig) != ed25519.SignatureSize {
		r.State, r.Detail = StateInvalid, "the tbs parameter is not <key id>.<signature>"
		return r, nil
	}
	r.KID = kid
	for _, k := range ks.Keys {
		if k.KID != kid || k.Alg != "Ed25519" || !slices.Contains(k.GTINs, p.GTIN) {
			continue
		}
		pub, err := base64.RawURLEncoding.DecodeString(k.PublicKey)
		if err != nil || len(pub) != ed25519.PublicKeySize {
			continue
		}
		if ed25519.Verify(ed25519.PublicKey(pub), Message(p), sig) {
			r.State = StateValid
			return r, nil
		}
		r.State, r.Detail = StateInvalid, "the signature does not match this GTIN, serial, batch and expiry"
		return r, nil
	}
	r.State, r.Detail = StateUnknownKey, "no synced key "+kid+" may sign GTIN "+p.GTIN
	return r, nil
}

// Parse reads a GS1 Digital Link with a GTIN and a serial ([prefix]/01/{gtin}[/22/{cpv}][/10/{lot}]/21/{serial},
// ?17=YYMMDD) and its tbs parameter. A GTIN shorter than 14 digits is padded with leading zeros.
func Parse(link string) (Pack, string, error) {
	u, err := url.Parse(strings.TrimSpace(link))
	if err != nil || (u.Scheme != "https" && u.Scheme != "http") || u.Host == "" {
		return Pack{}, "", errors.New("not an http(s) Digital Link")
	}
	segs := strings.Split(strings.Trim(u.EscapedPath(), "/"), "/")
	start := -1
	for i := 0; i+1 < len(segs); i++ {
		if segs[i] == "01" && (len(segs)-i)%2 == 0 {
			start = i
			break
		}
	}
	if start < 0 {
		return Pack{}, "", errors.New("no GTIN (01) in the link")
	}
	var p Pack
	for i := start; i+1 < len(segs); i += 2 {
		v, err := url.PathUnescape(segs[i+1])
		if err != nil || v == "" {
			return Pack{}, "", errors.New("a path value is not percent-encoded correctly")
		}
		switch segs[i] {
		case "01":
			p.GTIN = v
		case "10":
			p.Batch = v
		case "21":
			p.Serial = v
		case "22":
		default:
			return Pack{}, "", fmt.Errorf("unsupported qualifier %q", segs[i])
		}
	}
	if len(p.GTIN) > 14 || len(p.GTIN) < 8 || strings.Trim(p.GTIN, "0123456789") != "" {
		return Pack{}, "", errors.New("the GTIN is not 8 to 14 digits")
	}
	p.GTIN = strings.Repeat("0", 14-len(p.GTIN)) + p.GTIN
	if p.Serial == "" {
		return Pack{}, "", errors.New("no serial (21) in the link")
	}
	q, err := url.ParseQuery(u.RawQuery)
	if err != nil {
		return Pack{}, "", errors.New("the query is not well formed")
	}
	p.Expiry = q.Get("17")
	return p, q.Get(Param), nil
}
