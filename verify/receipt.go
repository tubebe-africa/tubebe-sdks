// Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
// SPDX-License-Identifier: Apache-2.0

package verify

import (
	"bytes"
	"errors"
	"fmt"

	"github.com/veraison/go-cose"
)

// A receipt is an RFC 9942 COSE Receipt: a COSE_Sign1 whose protected header names the verifiable data structure
// (label 395, value 1 = RFC9162_SHA256) and the log key (kid), whose unprotected header carries the inclusion proof
// (label 396, a map from proof type to proofs; -1 = inclusion proofs, each the CBOR array
// [tree_size, leaf_index, inclusion_path]), and whose detached payload is the Merkle root. A verifier recomputes the
// root from the leaf and the inclusion proof, supplies it as the payload and checks the signature: the receipt binds
// the leaf to a tree head signed by the log, in the shape SCITT (RFC 9943) transparent statements carry.
const (
	// VDSLabel is the protected header label of the verifiable data structure (RFC 9942).
	VDSLabel int64 = 395
	// VDSRFC9162SHA256 is the RFC9162_SHA256 verifiable data structure (RFC 9942 registry value 1).
	VDSRFC9162SHA256 int64 = 1
	// ProofsLabel is the unprotected header label of the verifiable data proofs map (RFC 9942).
	ProofsLabel int64 = 396
	// InclusionProofLabel is the key of inclusion proofs inside the proofs map (RFC 9942, RFC9162_SHA256).
	InclusionProofLabel int64 = -1
)

// ErrReceipt: the bytes are not a receipt in the expected shape.
var ErrReceipt = errors.New("evidence: malformed receipt")

// InclusionProof is the RFC 9942 inclusion proof of one leaf: the tree size, the leaf index and the audit path.
type InclusionProof struct {
	_         struct{} `cbor:",toarray"`
	TreeSize  uint64
	LeafIndex uint64
	Path      [][]byte
}

// Receipt is what a verified receipt states.
type Receipt struct {
	KID       string
	Inclusion InclusionProof
	// Root is the detached payload the signature covers, recomputed from the leaf and the proof.
	Root []byte
}

// VerifyReceipt checks a receipt for leafHash against the trusted keys: the shape, the key (ErrUnknownKey if the kid
// is not trusted), the root recomputed from the proof, and the signature over that root (ErrBadSignature).
func VerifyReceipt(receipt []byte, leafHash []byte, keys KeySet) (Receipt, error) {
	var msg cose.Sign1Message
	if err := msg.UnmarshalCBOR(receipt); err != nil {
		return Receipt{}, fmt.Errorf("%w: %v", ErrReceipt, err)
	}
	if msg.Payload != nil {
		return Receipt{}, fmt.Errorf("%w: payload must be detached", ErrReceipt)
	}
	alg, err := msg.Headers.Protected.Algorithm()
	if err != nil || alg != cose.AlgorithmEdDSA {
		return Receipt{}, fmt.Errorf("%w: alg must be EdDSA", ErrReceipt)
	}
	if v, ok := msg.Headers.Protected[VDSLabel]; !ok || !isInt(v, VDSRFC9162SHA256) {
		return Receipt{}, fmt.Errorf("%w: verifiable data structure must be RFC9162_SHA256", ErrReceipt)
	}
	kidRaw, _ := msg.Headers.Protected[cose.HeaderLabelKeyID].([]byte)
	kid := string(kidRaw)
	if !kidRe.MatchString(kid) {
		return Receipt{}, fmt.Errorf("%w: kid", ErrReceipt)
	}
	inc, err := inclusionFromHeader(msg.Headers.Unprotected[ProofsLabel])
	if err != nil {
		return Receipt{}, err
	}
	pub, ok := keys[kid]
	if !ok {
		return Receipt{}, ErrUnknownKey
	}
	root, err := RootFromInclusion(inc.LeafIndex, inc.TreeSize, leafHash, inc.Path)
	if err != nil {
		return Receipt{}, fmt.Errorf("%w: %v", ErrReceipt, err)
	}
	verifier, err := cose.NewVerifier(cose.AlgorithmEdDSA, pub)
	if err != nil {
		return Receipt{}, err
	}
	msg.Payload = root
	if err := msg.Verify(nil, verifier); err != nil {
		return Receipt{}, ErrBadSignature
	}
	return Receipt{KID: kid, Inclusion: inc, Root: root}, nil
}

func isInt(v any, want int64) bool {
	switch x := v.(type) {
	case int64:
		return x == want
	case uint64:
		return want >= 0 && x == uint64(want)
	case int:
		return int64(x) == want
	}
	return false
}

func inclusionFromHeader(v any) (InclusionProof, error) {
	m, ok := v.(map[any]any)
	if !ok {
		return InclusionProof{}, fmt.Errorf("%w: no proofs", ErrReceipt)
	}
	var list []any
	for k, val := range m {
		if isInt(k, InclusionProofLabel) {
			list, _ = val.([]any)
		}
	}
	if len(list) != 1 {
		return InclusionProof{}, fmt.Errorf("%w: exactly one inclusion proof", ErrReceipt)
	}
	raw, ok := list[0].([]byte)
	if !ok {
		return InclusionProof{}, fmt.Errorf("%w: inclusion proof is a byte string", ErrReceipt)
	}
	var inc InclusionProof
	if err := decMode.Unmarshal(raw, &inc); err != nil {
		return InclusionProof{}, fmt.Errorf("%w: inclusion proof: %v", ErrReceipt, err)
	}
	if again, err := encMode.Marshal(inc); err != nil || !bytes.Equal(again, raw) {
		return InclusionProof{}, fmt.Errorf("%w: inclusion proof is not canonical", ErrReceipt)
	}
	for _, p := range inc.Path {
		if len(p) != 32 {
			return InclusionProof{}, fmt.Errorf("%w: path hashes are 32 bytes", ErrReceipt)
		}
	}
	return inc, nil
}

// decodeCBOR decodes strict CBOR into v (shared by the bundle codec).
func decodeCBOR(data []byte, v any) error { return decMode.Unmarshal(data, v) }

// encodeCBOR encodes v deterministically (shared by the bundle codec).
func encodeCBOR(v any) ([]byte, error) { return encMode.Marshal(v) }

// ReceiptInclusion reads the inclusion proof a receipt carries, without verifying it (the verifier does that).
func ReceiptInclusion(receipt []byte) (InclusionProof, error) {
	var msg cose.Sign1Message
	if err := msg.UnmarshalCBOR(receipt); err != nil {
		return InclusionProof{}, fmt.Errorf("%w: %v", ErrReceipt, err)
	}
	return inclusionFromHeader(msg.Headers.Unprotected[ProofsLabel])
}
