// Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
// SPDX-License-Identifier: Apache-2.0

package verify

import (
	"bytes"
	"errors"
	"fmt"

	"github.com/transparency-dev/merkle/compact"
	"github.com/transparency-dev/merkle/proof"
)

// Tree is an append-only RFC 9162 Merkle tree over leaf hashes, held in memory. It builds roots, inclusion proofs and consistency proofs; the proof shapes come from the
// transparency-dev reference (proof.Inclusion, proof.Consistency), the node hashes from the leaves here, and every
// proof it makes verifies with the same package's RFC 9162 verifiers (VerifyInclusion, VerifyConsistency).
type Tree struct {
	leaves [][]byte
	nodes  map[compact.NodeID][]byte // memo of complete-subtree hashes above the leaves
}

// NewTree makes an empty tree.
func NewTree() *Tree { return &Tree{nodes: map[compact.NodeID][]byte{}} }

// ErrLeafSize: a leaf hash is not 32 bytes.
var ErrLeafSize = errors.New("evidence: a leaf hash is 32 bytes")

// Append adds a leaf hash and returns its index.
func (t *Tree) Append(leafHash []byte) (uint64, error) {
	if len(leafHash) != 32 {
		return 0, ErrLeafSize
	}
	t.leaves = append(t.leaves, bytes.Clone(leafHash))
	return uint64(len(t.leaves) - 1), nil // #nosec G115 -- a slice length is never negative
}

// Size is the number of leaves.
func (t *Tree) Size() uint64 { return uint64(len(t.leaves)) }

// LeafHash is the hash of leaf index.
func (t *Tree) LeafHash(index uint64) ([]byte, error) {
	if index >= t.Size() {
		return nil, fmt.Errorf("evidence: leaf %d of %d", index, t.Size())
	}
	return bytes.Clone(t.leaves[index]), nil
}

func (t *Tree) node(id compact.NodeID) []byte {
	if id.Level == 0 {
		return t.leaves[id.Index]
	}
	if h, ok := t.nodes[id]; ok {
		return h
	}
	child := compact.NewNodeID(id.Level-1, id.Index*2)
	h := Hasher.HashChildren(t.node(child), t.node(child.Sibling()))
	t.nodes[id] = h
	return h
}

// Root is the tree head of the first size leaves (RFC 9162 section 2.1.1, MTH); size 0 is the empty root.
func (t *Tree) Root(size uint64) ([]byte, error) {
	if size > t.Size() {
		return nil, fmt.Errorf("evidence: size %d of %d", size, t.Size())
	}
	if size == 0 {
		return Hasher.EmptyRoot(), nil
	}
	idsOf := compact.RangeNodes(0, size, nil)
	hashes := make([][]byte, len(idsOf))
	for i, id := range idsOf {
		hashes[i] = t.node(id)
	}
	rf := compact.RangeFactory{Hash: Hasher.HashChildren}
	r, err := rf.NewRange(0, size, hashes)
	if err != nil {
		return nil, err
	}
	return r.GetRootHash(nil)
}

func (t *Tree) hashes(n proof.Nodes) ([][]byte, error) {
	h := make([][]byte, len(n.IDs))
	for i, id := range n.IDs {
		h[i] = t.node(id)
	}
	return n.Rehash(h, Hasher.HashChildren)
}

// InclusionProof is the audit path of leaf index in the tree of size leaves (RFC 9162 section 2.1.3).
func (t *Tree) InclusionProof(index, size uint64) ([][]byte, error) {
	if size > t.Size() {
		return nil, fmt.Errorf("evidence: size %d of %d", size, t.Size())
	}
	n, err := proof.Inclusion(index, size)
	if err != nil {
		return nil, err
	}
	return t.hashes(n)
}

// ConsistencyProof proves the tree of size2 leaves extends the tree of size1 leaves (RFC 9162 section 2.1.4).
func (t *Tree) ConsistencyProof(size1, size2 uint64) ([][]byte, error) {
	if size2 > t.Size() {
		return nil, fmt.Errorf("evidence: size %d of %d", size2, t.Size())
	}
	n, err := proof.Consistency(size1, size2)
	if err != nil {
		return nil, err
	}
	return t.hashes(n)
}

// VerifyInclusion checks an audit path against a root (RFC 9162 section 2.1.3.2).
func VerifyInclusion(index, size uint64, leafHash []byte, path [][]byte, root []byte) error {
	return proof.VerifyInclusion(Hasher, index, size, leafHash, path, root)
}

// RootFromInclusion recomputes the root an audit path leads to.
func RootFromInclusion(index, size uint64, leafHash []byte, path [][]byte) ([]byte, error) {
	return proof.RootFromInclusionProof(Hasher, index, size, leafHash, path)
}

// VerifyConsistency checks a consistency proof between two roots (RFC 9162 section 2.1.4.2).
func VerifyConsistency(size1, size2 uint64, path [][]byte, root1, root2 []byte) error {
	return proof.VerifyConsistency(Hasher, size1, size2, path, root1, root2)
}
