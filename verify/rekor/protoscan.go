// Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
// SPDX-License-Identifier: Apache-2.0

package rekor

import (
	"bytes"
	"encoding/base64"
	"encoding/binary"
	"encoding/json"
)

// bodyBytesFields returns the byte values a canonicalised body carries, whatever its encoding. The live Rekor v2
// shard (log2025-1, checked 2026-12-07) answers canonical JSON (protojson): every bytes field is a standard base64
// string, so each string value that decodes is returned, at every nesting level. A body that is not JSON is walked
// as protobuf wire format (scanBytesFields). Both stay schema-free: a renamed or renumbered field can neither make a
// binding pass nor fail silently, because the digest and the signature are either there or not.
func bodyBytesFields(body []byte) []string {
	trimmed := bytes.TrimSpace(body)
	if len(trimmed) == 0 || trimmed[0] != '{' || !json.Valid(trimmed) {
		return scanBytesFields(body)
	}
	dec := json.NewDecoder(bytes.NewReader(trimmed))
	dec.UseNumber()
	var v any
	if err := dec.Decode(&v); err != nil {
		return nil
	}
	var out []string
	jsonStrings(v, 0, &out)
	return out
}

func jsonStrings(v any, depth int, out *[]string) {
	if depth > 16 {
		return
	}
	switch t := v.(type) {
	case map[string]any:
		for _, x := range t {
			jsonStrings(x, depth+1, out)
		}
	case []any:
		for _, x := range t {
			jsonStrings(x, depth+1, out)
		}
	case string:
		if b, err := base64.StdEncoding.DecodeString(t); err == nil {
			*out = append(*out, string(b))
		}
	}
}

// scanBytesFields walks a protobuf wire-format message without its schema and returns every length-delimited field
// value, at every nesting level: a value that itself parses as a message is both returned and descended into. It is
// enough to find a digest, a signature and a public key inside a hashedrekord body whatever the field numbers, and
// it never panics on garbage (a malformed buffer ends the walk).
func scanBytesFields(msg []byte) []string {
	var out []string
	walk(msg, 0, &out)
	return out
}

func walk(b []byte, depth int, out *[]string) bool {
	if depth > 8 {
		return false
	}
	for len(b) > 0 {
		tag, n := binary.Uvarint(b)
		if n <= 0 || tag>>3 == 0 {
			return false
		}
		b = b[n:]
		switch tag & 7 {
		case 0: // varint
			_, n := binary.Uvarint(b)
			if n <= 0 {
				return false
			}
			b = b[n:]
		case 1: // 64-bit
			if len(b) < 8 {
				return false
			}
			b = b[8:]
		case 5: // 32-bit
			if len(b) < 4 {
				return false
			}
			b = b[4:]
		case 2: // length-delimited
			l, n := binary.Uvarint(b)
			if n <= 0 || uint64(len(b)-n) < l { // #nosec G115 -- Uvarint read n <= len(b) bytes, so len(b)-n >= 0
				return false
			}
			end := n + int(l) // #nosec G115 -- l <= len(b)-n, checked above
			v := b[n:end]
			b = b[end:]
			*out = append(*out, string(v))
			if len(v) > 0 {
				walk(v, depth+1, out)
			}
		default: // groups and unknown wire types: stop
			return false
		}
	}
	return true
}
