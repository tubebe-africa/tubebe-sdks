# Security policy

## Reporting a vulnerability

Please do not open a public issue, pull request or discussion for a security problem.

E-mail **security@tubebe.africa** with:

- the package and version (`@tubebe/sdk` or `tubebe`, from `package.json` or `pip show tubebe`);
- what you found and how to reproduce it, with synthetic data only;
- the impact you expect.

We acknowledge reports within 2 business days, keep you informed while we investigate, and agree a disclosure date
with you. We credit reporters who want to be credited.

Never send real credentials, keys, tokens or personal data. If a report needs one to show the problem, describe it
and we will arrange a safe way to reproduce it in the sandbox.

## Scope

This policy covers the code in this repository: the TypeScript SDK (`typescript/`) and the Python SDK (`python/`).
A vulnerability in the Tubebe API or another Tubebe service goes to the same address.

## Supported versions

| Package | Supported |
|---|---|
| `@tubebe/sdk` 0.2.x | Yes |
| `tubebe` (Python) 0.2.x | Yes |

Fixes are released as a new patch version of the affected package. A published version is never replaced.
