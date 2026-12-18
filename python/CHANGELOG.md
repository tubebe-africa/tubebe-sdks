# Changelog

All notable changes to the `tubebe` Python package are recorded in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). The version follows
[Semantic Versioning](https://semver.org/spec/v2.0.0.html) and is tied to the API contract's version
(`info.version` of the API contract): `MAJOR.MINOR` is the contract's, and the patch number is the SDK's own.
Each release names the contract version it was generated from.

0.3.0 is the first version released to PyPI. 0.2.0 was prepared and checked, but never released.

## [Unreleased]

## [0.3.0] - 2026-12-16

Generated from API contract 0.3.0, the first public release. It covers every public operation and event type of the
contract as published on the developer portal (415 operations).

### Added

- A function for every public operation of the Tubebe API (`tubebe.api.<tag>.<operation>`, with `sync`,
  `sync_detailed`, `asyncio` and `asyncio_detailed`) and an attrs model for every schema (`tubebe.models`).
- `tubebe.connect` and `tubebe.from_env`: OAuth 2.0 client-credentials tokens from Tubebe ID, cached and refreshed,
  or your own token (`access_token`).
- An `Idempotency-Key` on every POST, kept across retries.
- Retries on 429, 500, 502, 503, 504 and connection failures for requests that are safe to repeat, honouring
  `Retry-After`.
- Cursor pagination (`paginate`, `pages`, `apaginate`, `apages`).
- Typed RFC 9457 problem errors (`ApiError`, `AuthenticationError`, `NetworkError`).
- Response header helpers (`etag`, `was_replayed`, `rate_limit`) and file upload (`upload_file`).
- Tolerant enums: a value the SDK does not know yet is kept as it is.
- Package metadata for the public index: licence file, project URLs, keywords, classifiers, `py.typed`, and this
  changelog.
