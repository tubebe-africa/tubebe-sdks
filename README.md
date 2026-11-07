# Tubebe SDKs

Client libraries for the [Tubebe API](https://developers.tubebe.africa), generated from its public OpenAPI 3.1
contract, with a small hand-written layer for tokens, idempotency, retries, pagination, problem errors and webhook
verification.

| Package | Directory | Registry |
|---|---|---|
| `@tubebe/sdk` (TypeScript, Node.js 20.3 or later) | [`typescript/`](typescript/) | npm |
| `tubebe` (Python 3.11 or later) | [`python/`](python/) | PyPI |

Each directory's README has the install steps, a quickstart and the full guide. The developer portal,
[developers.tubebe.africa](https://developers.tubebe.africa), has the API reference and the sandbox.

## What is here

- `typescript/`, `python/`: the two SDKs, their tests and examples.
- `contract/openapi.yaml`: the public API contract both SDKs are generated from (the same file as
  [developers.tubebe.africa/openapi.yaml](https://developers.tubebe.africa/openapi.yaml)).
- `contract/webhook-vectors.json`: test vectors for webhook signature verification (fake secrets only), and
  `contract/requests.json`: the requests the contract tests send.
- `tools/`: the checks run on every pull request and release (licence headers, dependency licences, sign-offs,
  release rules).

The SDKs are regenerated from the contract by Tubebe for each release, so changes to generated files are made in the
contract, not here. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Licence

The SDK client code in this repository is licensed under the [Apache License 2.0](LICENSE); see [NOTICE](NOTICE) and
[THIRD_PARTY_NOTICES](THIRD_PARTY_NOTICES). Only this client code is licensed this way: the Tubebe platform and API
service are proprietary and are not part of this repository. Your use of the Tubebe API itself is governed by the
terms you accept when you get API access, whatever SDK you use.

The licence does not grant any right to use Tubebe's names or marks (Apache License 2.0, section 6).

## Security

Report security problems to security@tubebe.africa, not in a public issue. See [SECURITY.md](SECURITY.md).
