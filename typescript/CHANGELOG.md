# Changelog

All notable changes to `@tubebe/sdk` are recorded in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). The version follows
[Semantic Versioning](https://semver.org/spec/v2.0.0.html) and is tied to the API contract's version
(`info.version` of the API contract): `MAJOR.MINOR` is the contract's, and the patch number is the SDK's own.
Each release names the contract version it was generated from.

0.3.0 is the first version released to npm. 0.2.0 was prepared and checked, but never released.

## [Unreleased]

## [0.3.0] - 2026-12-16

Generated from API contract 0.3.0, the first public release. It covers every public operation and event type of the
contract as published on the developer portal (415 operations).

### Added

- A typed client for every public operation of the Tubebe API (`Tubebe`, with `GET`, `POST`, `PATCH`, `DELETE`
  and `raw`), with paths, parameters, bodies and responses typed from the contract.
- OAuth 2.0 client-credentials tokens from Tubebe ID, cached and refreshed, or your own token
  (`accessToken`).
- An `Idempotency-Key` on every POST, kept across retries.
- Retries on 429, 500, 502, 503, 504 and connection failures for requests that are safe to repeat, honouring
  `Retry-After`.
- Cursor pagination (`paginate`, `pages`).
- Typed RFC 9457 problem errors (`ApiError`, `AuthenticationError`, `NetworkError`, `isApiError`).
- Response header helpers (`etag`, `wasReplayed`, `rateLimit`) and file upload (`uploadFile`).
- Package metadata for the public registry: licence file, repository, homepage, keywords, `exports` map with
  types, and this changelog.
