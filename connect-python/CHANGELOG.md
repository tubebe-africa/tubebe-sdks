# Changelog

All notable changes to `tubebe-connect` are recorded in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). The version follows
[Semantic Versioning](https://semver.org/spec/v2.0.0.html) and moves with the Tubebe SDKs: `MAJOR.MINOR` is the API
contract's (`info.version`), and the patch number is the package's own.

## [Unreleased]

## [0.3.0] - 2026-12-16

The first public release, built on `tubebe` 0.3.0 (API contract 0.3.0). Earlier versions (0.1.0) were used only inside
Tubebe's sandbox programme and were never released.

### Added

- The adapter contract (`Adapter`), the `Runner` over the `/events` log and the source system's own cursors, the
  `Gateway` (the `Tubebe-Connection` header, derived idempotency keys, the kit gate, problems classified), idempotency
  keys, `MemoryStore` and `FileStore`, and `stock_authority`.
- The mapping engine for `tubebe.mapping/1` templates, its fixture runner and `MappingRuntime`, giving the same
  results as the TypeScript and Go engines.
- The capability manifest (`tubebe.connector/1`) and its checks.
- The `tubebe-connect` command: `init`, `test` and `manifest`.
- Package metadata for the public index: licence files and project URLs. The `api` extra installs the `tubebe` SDK.
