# Changelog

All notable changes to `developers.tubebe.africa/sdk/verify` and `tubebe-verify`. The format is
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/); versions follow [Semantic Versioning](https://semver.org/)
and are tagged `verify/vX.Y.Z` in the public repository.

## [Unreleased]

The first release, 0.1.0 (`verify/v0.1.0`), once its release PR dates this section.

### Added

- The evidence model: the envelope, its Core Deterministic CBOR canonical form, the salted domain-separated leaf, the
  RFC 9162 Merkle tree and proofs, the C2SP signed-note checkpoint, witness cosignatures (cosignature/v1), and the
  RFC 9942 COSE receipt.
- The proof bundle (versions 1 and 2, CBOR or JSON) and its verification, answering one of five states.
- Offline verification of the notaries' own receipts: a Sigstore Rekor v2 entry (`rekor`) and an RFC 3161 time-stamp
  token (`tsa`).
- `tubebe-verify`, the command-line verifier (exit code = state), with `-version`.
- SPEC.md: the bundle format and the verification steps.
- `signedlink` and `tubebe-verify -link`: the offline check of a brand's signed Digital Link (secure codes) against
  the brands' saved signing keys, answering valid, invalid, unknown_key or unsigned.
