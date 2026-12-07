// Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
// SPDX-License-Identifier: Apache-2.0

package verify

import (
	"bytes"
	"crypto/ed25519"
	"crypto/sha256"
	"encoding/base64"
	"encoding/binary"
	"encoding/hex"
	"encoding/json"
	"errors"
	"fmt"
	"regexp"
	"sort"
	"strconv"
	"strings"
	"time"
)

// Witness cosignatures (C2SP tlog-cosignature, "cosignature/v1"). A witness is an independent party that
// keeps the latest checkpoint it saw of each log, accepts a newer checkpoint only with a consistency proof from the
// one it has, and signs the checkpoint body with the time it did so. Its signature line sits in the note's signature
// block beside the log's own: "— <witness name> <base64(key hash || timestamp || signature)>", where the key hash is
// the first four bytes of SHA-256(name || "\n" || 0x04 || public key) (0x04 is the cosignature/v1 algorithm byte, as
// 0x01 is the plain Ed25519 note signature's), the timestamp is eight bytes big-endian Unix seconds, and the Ed25519
// signature is over "cosignature/v1\n" || "time <unix>\n" || the checkpoint body. The witness's verifier key is the
// C2SP string "<name>+<hex key hash>+<base64(0x04 || public key)>".
//
// The policy is k of n (Tubebe requires at least one witness outside Tubebe): a bundle whose
// checkpoint carries fewer than k cosignatures by the configured witnesses is capped at pending by the verifier, a
// cosignature by a configured witness that does not verify is proof_invalid, and lines of witnesses the verifier does
// not know are ignored (anyone may cosign a public checkpoint; only the configured ones count).

const (
	algEd25519       byte = 0x01
	algCosignatureV1 byte = 0x04
	// cosignaturePrefix starts the message a cosignature/v1 signs.
	cosignaturePrefix = "cosignature/v1\n"
	cosignatureRawLen = 4 + 8 + ed25519.SignatureSize
)

var (
	// ErrBadCosignature: a configured witness's signature line does not verify against that witness's key.
	ErrBadCosignature = errors.New("evidence: a witness cosignature does not verify")
	// ErrVerifierKey: a C2SP verifier key string is malformed.
	ErrVerifierKey = errors.New("evidence: malformed verifier key")

	witnessNameRe = regexp.MustCompile(`^[a-zA-Z0-9][a-zA-Z0-9._/-]{0,120}$`)
)

// Witness is one configured witness: its name (the signer name on the note) and its cosignature key.
type Witness struct {
	Name string
	Key  ed25519.PublicKey
}

// keyHashAlg is the four-byte key hint of C2SP signed notes: SHA-256(name || "\n" || alg || key)[:4].
func keyHashAlg(name string, alg byte, pub ed25519.PublicKey) []byte {
	h := sha256.New()
	h.Write([]byte(name))
	h.Write([]byte("\n"))
	h.Write([]byte{alg})
	h.Write(pub)
	return h.Sum(nil)[:4]
}

// ParseVerifierKey reads a C2SP verifier key "<name>+<hex hash>+<base64(alg || key)>" and returns the name, the
// algorithm byte (0x01: Ed25519 note signatures, a log's key; 0x04: cosignature/v1, a witness's key) and the key. The
// hash must be the key's.
func ParseVerifierKey(s string) (name string, alg byte, key ed25519.PublicKey, err error) {
	parts := strings.SplitN(strings.TrimSpace(s), "+", 3) // the base64 part may itself contain '+'
	if len(parts) != 3 || !witnessNameRe.MatchString(parts[0]) {
		return "", 0, nil, fmt.Errorf("%w: name+hash+key", ErrVerifierKey)
	}
	raw, err := base64.StdEncoding.DecodeString(parts[2])
	if err != nil || len(raw) != 1+ed25519.PublicKeySize {
		return "", 0, nil, fmt.Errorf("%w: key is base64(algorithm byte || 32-byte Ed25519 key)", ErrVerifierKey)
	}
	alg, key = raw[0], ed25519.PublicKey(raw[1:])
	if alg != algEd25519 && alg != algCosignatureV1 {
		return "", 0, nil, fmt.Errorf("%w: algorithm 0x%02x is not Ed25519 (0x01) or cosignature/v1 (0x04)", ErrVerifierKey, alg)
	}
	hash, err := hex.DecodeString(parts[1])
	if err != nil || !bytes.Equal(hash, keyHashAlg(parts[0], alg, key)) {
		return "", 0, nil, fmt.Errorf("%w: the hash is not the key's", ErrVerifierKey)
	}
	return parts[0], alg, key, nil
}

// ParseWitness reads a witness's verifier key (algorithm 0x04).
func ParseWitness(s string) (Witness, error) {
	name, alg, key, err := ParseVerifierKey(s)
	if err != nil {
		return Witness{}, err
	}
	if alg != algCosignatureV1 {
		return Witness{}, fmt.Errorf("%w: %s is not a cosignature/v1 (0x04) key", ErrVerifierKey, name)
	}
	return Witness{Name: name, Key: key}, nil
}

// VerifierKey is the witness's C2SP verifier key string.
func (w Witness) VerifierKey() string {
	return w.Name + "+" + hex.EncodeToString(keyHashAlg(w.Name, algCosignatureV1, w.Key)) + "+" + base64.StdEncoding.EncodeToString(append([]byte{algCosignatureV1}, w.Key...))
}

// Cosignature is one verified witness cosignature on a checkpoint.
type Cosignature struct {
	Witness string    `json:"witness"`
	Time    time.Time `json:"time"`
}

// WitnessPolicy is the verifier's witness requirement: at least K distinct cosignatures among Witnesses. K of 0 (or
// no witnesses) means no requirement: cosignatures are still verified when present.
type WitnessPolicy struct {
	K         int
	Witnesses []Witness
}

// ParseWitnessPolicy reads the policy file {"k": <int>, "witnesses": ["<verifier key>", ...]}.
func ParseWitnessPolicy(spec []byte) (*WitnessPolicy, error) {
	var in struct {
		K         int      `json:"k"`
		Witnesses []string `json:"witnesses"`
	}
	dec := json.NewDecoder(bytes.NewReader(spec))
	dec.DisallowUnknownFields()
	if err := dec.Decode(&in); err != nil {
		return nil, fmt.Errorf("evidence: witness policy: %w", err)
	}
	p := &WitnessPolicy{K: in.K}
	seen := map[string]bool{}
	for _, s := range in.Witnesses {
		w, err := ParseWitness(s)
		if err != nil {
			return nil, fmt.Errorf("evidence: witness policy: %w", err)
		}
		if seen[w.Name] {
			return nil, fmt.Errorf("evidence: witness policy: %s listed twice", w.Name)
		}
		seen[w.Name] = true
		p.Witnesses = append(p.Witnesses, w)
	}
	if p.K < 0 || p.K > len(p.Witnesses) {
		return nil, fmt.Errorf("evidence: witness policy: k must be 0 to %d", len(p.Witnesses))
	}
	return p, nil
}

// String is "k of n" with the names.
func (p *WitnessPolicy) String() string {
	names := make([]string, len(p.Witnesses))
	for i, w := range p.Witnesses {
		names[i] = w.Name
	}
	return fmt.Sprintf("%d of %d (%s)", p.K, len(p.Witnesses), strings.Join(names, ", "))
}

// Cosignatures returns the cosignatures on a note by the policy's witnesses, each verified; a configured witness's
// line that does not verify is ErrBadCosignature, lines of other signers are ignored, and a witness counts once.
func (p *WitnessPolicy) Cosignatures(note []byte) ([]Cosignature, error) {
	body, lines, err := splitNote(note)
	if err != nil {
		return nil, err
	}
	byName := map[string]Witness{}
	for _, w := range p.Witnesses {
		byName[w.Name] = w
	}
	var out []Cosignature
	seen := map[string]bool{}
	for _, line := range lines {
		name, raw, err := parseSignatureLine(line)
		if err != nil {
			return nil, err
		}
		w, ok := byName[name]
		if !ok {
			continue
		}
		if len(raw) != cosignatureRawLen {
			return nil, fmt.Errorf("%w: %s's line is not a cosignature/v1", ErrBadCosignature, name)
		}
		ts := binary.BigEndian.Uint64(raw[4:12])
		if !ed25519.Verify(w.Key, cosignedMessage(ts, body), raw[12:]) {
			return nil, fmt.Errorf("%w: %s", ErrBadCosignature, name)
		}
		if seen[name] {
			continue
		}
		seen[name] = true
		out = append(out, Cosignature{Witness: name, Time: time.Unix(int64(ts), 0).UTC()}) // #nosec G115 -- a Unix time in seconds fits int64
	}
	sort.Slice(out, func(i, j int) bool { return out[i].Witness < out[j].Witness })
	return out, nil
}

// Met answers whether cosignatures satisfy the policy.
func (p *WitnessPolicy) Met(cs []Cosignature) bool { return p == nil || len(cs) >= p.K }

// cosignedMessage is what a cosignature/v1 signs.
func cosignedMessage(unix uint64, body []byte) []byte {
	return append([]byte(cosignaturePrefix+"time "+strconv.FormatUint(unix, 10)+"\n"), body...)
}

// CosignatureLine makes a witness's signature line over a checkpoint body at time t (the test witness and the
// fixtures; a real witness signs on its own side).
func CosignatureLine(name string, key ed25519.PrivateKey, body []byte, t time.Time) []byte {
	unix := uint64(t.Unix()) // #nosec G115 -- times after 1970
	raw := make([]byte, 0, cosignatureRawLen)
	raw = append(raw, keyHashAlg(name, algCosignatureV1, key.Public().(ed25519.PublicKey))...)
	raw = binary.BigEndian.AppendUint64(raw, unix)
	raw = append(raw, ed25519.Sign(key, cosignedMessage(unix, body))...)
	return []byte("— " + name + " " + base64.StdEncoding.EncodeToString(raw) + "\n")
}

// AppendCosignatures returns the note with the signature lines added to its signature block. Lines already present
// (byte for byte) are not added twice.
func AppendCosignatures(note []byte, lines ...[]byte) []byte {
	out := bytes.Clone(note)
	if len(out) > 0 && out[len(out)-1] != '\n' {
		out = append(out, '\n')
	}
	for _, l := range lines {
		l = bytes.TrimRight(l, "\n")
		if len(l) == 0 || bytes.Contains(out, append(bytes.Clone(l), '\n')) {
			continue
		}
		out = append(append(out, l...), '\n')
	}
	return out
}

// LogNote is the note without its witness cosignature lines (cosignature/v1, 76 bytes decoded): the log's own signed
// note, which is what the notaries recorded (the worker submits the checkpoint as the log signed it, and witnesses'
// lines are appended later, row by row). A note without cosignatures is returned unchanged, byte for byte.
func LogNote(note []byte) ([]byte, error) {
	body, lines, err := splitNote(note)
	if err != nil {
		return nil, err
	}
	kept := make([]string, 0, len(lines))
	for _, line := range lines {
		_, raw, err := parseSignatureLine(line)
		if err != nil {
			return nil, err
		}
		if len(raw) == cosignatureRawLen {
			continue
		}
		kept = append(kept, line)
	}
	if len(kept) == 0 {
		return nil, fmt.Errorf("%w: no signature of the log itself", ErrMalformed)
	}
	out := append(bytes.Clone(body), '\n') // body ends in its own newline; this is the blank line
	return append(out, []byte(strings.Join(kept, "\n")+"\n")...), nil
}

// NoteBody is the signed body of a note (the lines before the blank line, newline-terminated).
func NoteBody(note []byte) ([]byte, error) {
	body, _, err := splitNote(note)
	return body, err
}

// splitNote cuts a signed note into its body and its signature lines.
func splitNote(note []byte) (body []byte, lines []string, err error) {
	body, sigs, ok := bytes.Cut(note, []byte("\n\n"))
	if !ok {
		return nil, nil, fmt.Errorf("%w: no signature block", ErrMalformed)
	}
	body = append(bytes.Clone(body), '\n')
	lines = strings.Split(strings.TrimSuffix(string(sigs), "\n"), "\n")
	return body, lines, nil
}

// parseSignatureLine reads "— <name> <base64>" and returns the name and the decoded bytes.
func parseSignatureLine(line string) (string, []byte, error) {
	if !strings.HasPrefix(line, "— ") {
		return "", nil, fmt.Errorf("%w: signature line", ErrMalformed)
	}
	name, enc, ok := strings.Cut(strings.TrimPrefix(line, "— "), " ")
	if !ok || name == "" {
		return "", nil, fmt.Errorf("%w: signature line", ErrMalformed)
	}
	raw, err := base64.StdEncoding.DecodeString(enc)
	if err != nil || len(raw) <= 4 {
		return "", nil, fmt.Errorf("%w: signature", ErrMalformed)
	}
	return name, raw, nil
}
