# Changelog

All notable changes to `@tubebe/connect` are recorded in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). The version follows
[Semantic Versioning](https://semver.org/spec/v2.0.0.html) and moves with the Tubebe SDKs: `MAJOR.MINOR` is the API
contract's (`info.version`), and the patch number is the package's own.

## [Unreleased]

## [0.3.0] - 2026-12-16

The first public release, built on `@tubebe/sdk` 0.3.0 (API contract 0.3.0). Earlier versions (0.1.0) were used only inside
Tubebe's sandbox programme and were never released.

### Added

- The adapter contract every connector implements (`connect`, `capabilities`, `health`, `handles`, `applyEvent`,
  `pullKinds`, `pull`, `applyRecord`) and the capability manifest (`tubebe.connector/1`) with its checks.
- The mapping engine for `tubebe.mapping/1` templates, its fixture runner, and the run-time template store
  (`MappingRuntime`): a template loads only after its fixtures pass.
- The sync runner over the `/events` log and the source system's own cursors, with retries, dead letters, replay and
  sync reports; `ConnectHost` for many connections in one process; `ApiMessageLog`.
- `TubebeGateway`: `@tubebe/sdk` with the connector rules (the `Tubebe-Connection` header, derived idempotency keys,
  problems classified as transient, stopping or permanent).
- Idempotency keys and operation IDs from the source system's natural identity; the durable store interface
  (`MemoryStore`, `FileStore`); the stock-of-record check; a webhook receiver that wakes the runner; exact decimals.
- The `tubebe-connect` command: `init` (scaffold), `test`, `render` and `manifest`.
- Package metadata for the public registry: compiled JavaScript with type declarations in `dist/`, the licence
  files, and `@tubebe/sdk` as a peer dependency.
