# tubebe-verify

Check a Tubebe proof bundle yourself, offline, without trusting Tubebe.

When Tubebe records evidence (a delivery, a product check, a trace event), it appends it to an append-only log. That
log's tree head is signed and can be cosigned by independent witnesses and notarised by independent notaries
(Sigstore Rekor, an RFC 3161 time-stamp authority). A **proof bundle** is what a consented reader receives for one
piece of evidence. This module and its command check that bundle with no network access and no clock, so you never
have to rely on Tubebe saying "verified".

- `tubebe-verify`: the command-line verifier.
- `developers.tubebe.africa/sdk/verify`: the Go package (the evidence model and `VerifyWithPolicy`), with `rekor` and
  `tsa` for the notaries' receipts.
- [SPEC.md](SPEC.md): the bundle format and every check, so you can write your own verifier.

Licensed under the Apache License 2.0 (LICENSE, NOTICE). The Tubebe platform itself is not part of this module.

## Install

A signed binary for Linux, macOS and Windows (amd64 and arm64) is attached to each `verify/vX.Y.Z` release of the
public SDK repository, with `SHA256SUMS` and Sigstore bundles. Check one before you run it:

```bash
sha256sum -c SHA256SUMS --ignore-missing
cosign verify-blob --bundle SHA256SUMS.sigstore.json \
  --certificate-identity-regexp '^https://github.com/tubebe-africa/tubebe-sdks/' \
  --certificate-oidc-issuer https://token.actions.githubusercontent.com SHA256SUMS
```

Or build it with Go 1.27 or later:

```bash
go install developers.tubebe.africa/sdk/verify/cmd/tubebe-verify@latest
```

## Use

Fetch Tubebe's public verification material once: `GET /v1/evidence/trust`. Save `log_keys` as `log-keys.json`,
`witness_policy` as `witnesses.json`, and `notaries.rekor_public_key_pem` and `notaries.tsa_ca_chain_pem` as PEM files.
Rekor's public key and the time-stamp authority's CA chain can, and should, also be taken from their own publishers.

```bash
tubebe-verify -bundle proof.cbor -keys log-keys.json \
  -rekor-key rekor.pub -tsa-ca tsa-chain.pem -witnesses witnesses.json
```

It prints each check and the state, and the exit code is the state:

| Exit | State | Meaning |
|---|---|---|
| 0 | `confirmed` | The proof verifies, a notary's own receipt verified here, and the witness policy is met. |
| 2 | `pending` | The proof verifies; notarisation is not verified here yet, or too few witnesses cosigned. |
| 3 | `not_anchored` | The proof verifies against Tubebe's signed tree head; no notary has recorded it. |
| 4 | `proof_invalid` | Something does not verify. The failing step is named. |
| 5 | `unknown_key` | Signed by a key that is not in your trusted set. |
| 1 | | A usage error or an unreadable file. |

Without `-rekor-key` or `-tsa-ca`, a notary's receipt is not checked and the answer is at most `pending`. Without
`-witnesses`, cosignatures are not checked. `-json` prints the full result; `-version` prints the version.

## From Go

```go
import "developers.tubebe.africa/sdk/verify"

b, err := verify.DecodeBundle(raw)          // CBOR or JSON
keys, err := verify.ParseKeySet(logKeysJSON)
r := verify.VerifyWithPolicy(b, keys, verify.ProviderTrust{}, nil)
fmt.Println(r.State)                         // confirmed, pending, not_anchored, proof_invalid, unknown_key
```

## Signed links (secure codes)

A brand on Tubebe can print a signed GS1 Digital Link on packs that carry a secure code. The link carries one extra
query parameter, `tbs=<key id>.<signature>`: an Ed25519 signature by the brand's own key over the pack's GTIN, serial,
batch and expiry. The brands' signing keys are available to authenticated partners when signed codes are switched
on; save the key set as a file, then check a scanned link offline:

```bash
tubebe-verify -link 'https://id.tubebe.africa/01/09506000134352/10/PC12365/21/7Q2KX9M4TB1R?17=271231&tbs=...'   -signing-keys signing-keys.json
```

| Exit | Answer | Meaning |
|---|---|---|
| 0 | `valid` | The brand's key signed exactly this GTIN, serial, batch and expiry. |
| 4 | `invalid` | The signature does not match: a serial nobody issued, or a batch or expiry changed. |
| 5 | `unknown_key` | No saved key of that id may sign this GTIN. Sync again; if it persists, treat it as invalid. |
| 6 | `unsigned` | The link carries no signature. |

An exact copy of a real pack's code is still `valid` offline. Only the online reveal of the pack's hidden code tells a
copy from the original. `tbs` is a Tubebe parameter, not the GS1 Digital Signature (AI 8030). From Go:
`signedlink.Verify(link, keys)` with `signedlink.ParseKeySet(raw)`; the signed message is
`tubebe-signed-link/1`, GTIN-14, serial, batch and expiry (YYMMDD), one per line.

## What a proof does not show

A bundle proves that a record was in Tubebe's log under a signed tree head at a time an independent party states. It
does not prove that the facts behind the record are true, and it carries none of them: no payload, product code,
serial, personal data, location or organisation.

## Reporting a security issue

See SECURITY.md in the repository root. Please do not open a public issue for a vulnerability.
