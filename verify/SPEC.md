# Tubebe proof bundle: format and verification (version 2)

This document specifies the proof bundle Tubebe gives a consented reader and the checks an offline verifier makes. It
is normative for `developers.tubebe.africa/sdk/verify` (this module) and `tubebe-verify`. Anyone may write another
verifier from it; the fixtures in `cmd/tubebe-verify/testdata` are its test vectors.

The key words MUST, MUST NOT and SHOULD are to be read as in RFC 2119.

## 1. What a bundle proves, and what it does not

A bundle proves that one piece of evidence (an envelope) was recorded in Tubebe's append-only evidence log, under a
tree head the log signed, and, when notarised, that an independent notary recorded that tree head at a time the notary
states. It does not prove that the facts the envelope refers to are true, and it carries none of them: no payload, no
product code, serial or lot, no personal data, no location and no tenant.

## 2. Encodings

A bundle is CBOR or JSON. A verifier MUST accept both and MUST tell them apart by the first non-whitespace byte (`{`
is JSON).

- **CBOR** (RFC 8949): Tubebe writes the Core Deterministic encoding. A verifier MUST refuse indefinite lengths,
  tags, duplicate map keys and unknown fields.
- **JSON**: the same field names; byte strings are standard base64 with padding (RFC 4648 section 4). A verifier
  MUST refuse unknown fields.

## 3. The bundle

| Field | Type | Meaning |
|---|---|---|
| `version` | integer | 1 or 2. Version 2 adds `anchors[].evidence`. A version 1 bundle MUST NOT carry it. |
| `envelope` | map | The envelope (section 4). |
| `domain` | text | The leaf domain: `tubebe/evidence/` followed by `envelope.evidence_type`. |
| `nonce` | bytes (32) | The per-evidence salt, released to the reader by consent. |
| `leaf_index` | unsigned | The leaf's position in the log. |
| `tree_size` | unsigned | The size of the tree the inclusion path is for. It MUST equal the checkpoint's size. |
| `inclusion_path` | array of bytes (32 each) | The RFC 9162 audit path from the leaf to the root. |
| `checkpoint` | bytes | The signed checkpoint note (section 6), with any witness cosignatures (section 7). |
| `receipt` | bytes | The COSE receipt (section 8). |
| `anchors` | array of maps, optional | The notaries' records of the checkpoint (section 9). |

## 4. The envelope and its canonical bytes

| Field (CBOR and JSON name) | Rule |
|---|---|
| `schema_version` | `"1"` |
| `evidence_type` | `^[a-z][a-z0-9_.]{1,60}$` |
| `canonicalisation_alg` | `"cbor/rfc8949-core-deterministic"` |
| `hash_alg` | `"sha-256"` |
| `evidence_id` | `evd_` followed by a 26-character ULID (Crockford base 32) |
| `source_event_id`, `actor_ref`, `org_ref`, `device_ref`, `key_id`, `signature_ref`, `prior_evidence_ref` | Optional opaque references: `^[A-Za-z0-9_.:/-]{1,120}$`, and never digits alone. Omitted when empty. |
| `event_time`, `received_time` | RFC 3339 in UTC, ending in `Z`, in its shortest form (no trailing zeros in the fraction) |
| `payload_digest` | 32 bytes: the SHA-256 of the stored record |
| `evidence_class`, `provenance_confidence_class`, `retention_class`, `consent_purpose` | `^[a-z][a-z0-9_]{0,40}$` |

The **canonical bytes** are the RFC 8949 Core Deterministic CBOR encoding of the envelope as a map with the names
above (definite lengths, keys sorted bytewise, no tags, no floats, empty optional references omitted). A verifier MUST
check every rule and MUST NOT verify an envelope that breaks one.

## 5. The leaf

```
preimage = len(domain) || domain || len(schema_version) || schema_version || nonce || canonical
leaf     = SHA-256(0x00 || preimage)
```

Each length is one byte (domain and schema version are 1 to 255 bytes). The `0x00` prefix is RFC 9162's leaf prefix;
interior nodes are `SHA-256(0x01 || left || right)`. The nonce makes a leaf impossible to recompute without the bundle.

## 6. The checkpoint

The checkpoint is a [C2SP signed note](https://c2sp.org/signed-note) whose body is a
[C2SP tlog-checkpoint](https://c2sp.org/tlog-checkpoint) of exactly three lines, each ending in a newline:

```
tubebe.africa/evidence-log/<environment>
<tree size, decimal>
<root, standard base64>
```

The body is followed by a blank line and one or more signature lines, `— <name> <base64(key hash || signature)>`.

- The log signs with Ed25519. Its key hash is the first four bytes of `SHA-256(name || "\n" || 0x01 || public key)`,
  and the name is the key id.
- A key id is `sbx-` (sandbox) or `prd-` (production), then 1 to 40 lowercase letters, digits and hyphens.
- The origin's environment MUST be the environment the key id names: a sandbox checkpoint never verifies against a
  production key.
- A verifier finds a line by a trusted key (matching name and key hash) and verifies its signature over the body.
  Lines of other signers are ignored here.
- If no line is by a trusted key, the state is `unknown_key`. A trusted key's signature that fails is `proof_invalid`.

**Trusted keys** are a JSON array of RFC 8037 JWKs (`kty` `OKP`, `crv` `Ed25519`, `x`, `kid`). A key with `revoked`
true is not trusted. Tubebe publishes its log keys, witness policy and notaries' public material at
`GET /v1/evidence/trust` (`log_keys`, `witness_policy`, `notaries`).

## 7. Witness cosignatures

A witness cosigns the checkpoint body with a [C2SP tlog-cosignature](https://c2sp.org/tlog-cosignature) line,
`— <witness name> <base64(key hash || timestamp || signature)>`:

- the key hash is the first four bytes of `SHA-256(name || "\n" || 0x04 || public key)`;
- the timestamp is 8 bytes, big-endian Unix seconds;
- the Ed25519 signature is over `"cosignature/v1\n" || "time <unix seconds>\n" || body`.

A **witness policy** is `{"k": <n>, "witnesses": ["<name>+<hex key hash>+<base64(0x04 || public key)>", ...]}`.
With a policy, a verifier verifies every line by a listed witness; one that fails is `proof_invalid`. Each witness
counts once, and fewer than `k` caps the state at `pending`. Without a policy, cosignatures are not checked.

The **log note** is the checkpoint without its cosignature lines: the note as the log signed it, which is what the
notaries recorded.

## 8. The receipt

The receipt is an RFC 9942 COSE Receipt, a COSE_Sign1 (RFC 9052):

- **Protected header:** `alg` EdDSA (-8), `kid` (the log key id, as bytes), and label 395 (verifiable data
  structure) = 1 (RFC9162_SHA256).
- **Unprotected header:** label 396 (proofs), a map whose key -1 (inclusion proofs) holds an array of byte strings.
  The first is the CBOR array `[tree_size, leaf_index, [path...]]`.
- **Payload:** detached. The verifier supplies the root it recomputes from the leaf and the proof, and checks the
  signature over it.

The recomputed root MUST equal the checkpoint's root, the proof's size and index MUST equal the checkpoint's size and
the bundle's leaf index, and the receipt's key MUST be of the checkpoint key's environment. An untrusted `kid` is
`unknown_key`.

## 9. Anchors

Each anchor record has these fields:
- `provider`: `rekor` or `tsa`;
- `status`: `pending`, `confirmed` or `failed`;
- `checkpoint_hash`: 32 bytes, the SHA-256 of the log note;
- optionally `reference`, `at`, and (version 2) `evidence`.

A `checkpoint_hash` that is not the log note's is `proof_invalid`.

**`rekor`.** The evidence is a Sigstore Rekor v2 TransparencyLogEntry (protobuf JSON). A verifier with Rekor's public
key MUST check three things:
1. The entry's inclusion proof reaches the root of the Rekor checkpoint it carries, and that checkpoint is signed by
   Rekor's key. The leaf is the RFC 6962 leaf hash of `canonicalizedBody`.
2. `canonicalizedBody` carries the 64-byte SHA-512 of the log note.
3. `canonicalizedBody` carries a 64-byte Ed25519ph signature over that digest by a trusted Tubebe log key. A key the
   body itself carries counts for nothing.

**`tsa`.** The evidence is JSON: `{"token": base64 DER TimeStampToken, "nonce": base64, "url", "gen_time", "serial"}`.
A verifier with the time-stamp authority's CA chain MUST check four things:
1. The message imprint is SHA-256 of the log note.
2. The nonce, when present, is echoed.
3. The CMS signature holds.
4. The signer chains to the CA bundle with the time-stamping extended key usage.

## 10. Verification and the five states

A verifier runs these steps in order and stops at the first failure:

1. Canonicalisation (section 4).
2. The leaf (section 5).
3. The checkpoint signature and origin (section 6).
4. The witness policy, when given (section 7).
5. The inclusion of the leaf in the checkpoint's tree.
6. The receipt (section 8).
7. The anchors (section 9).

| State | Exit code | Meaning |
|---|---|---|
| `confirmed` | 0 | The chain verifies, and at least one notary's own receipt verified here against the trust material given. The witness policy, if given, is met. |
| `pending` | 2 | The chain verifies, but anchoring is pending or reported confirmed without a receipt verified here, or the witness policy is not met. |
| `not_anchored` | 3 | The chain verifies; no anchor is recorded. |
| `proof_invalid` | 4 | Something does not verify. The failing step is named. |
| `unknown_key` | 5 | The checkpoint or receipt is signed by a key outside the trusted set. |

Exit code 1 is a usage error or an unreadable file. A verifier MUST NOT answer `confirmed` for a notary whose receipt
it did not check itself. A failed anchor counts for nothing; it does not invalidate the bundle.
