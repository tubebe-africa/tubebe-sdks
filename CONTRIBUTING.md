# Contributing to the Tubebe Connector Kit

Thank you for helping. The Tubebe Connector Kit helps businesses connect their systems to the Tubebe trade network.
It is maintained by Tubebe Transport and Courier Services Ltd and published under the Apache License 2.0.

This repository holds the kit's SDKs: `@tubebe/sdk` for TypeScript (`typescript/`) and `tubebe` for Python
(`python/`). Both are generated from the public API contract (`contract/openapi.yaml`) with a small hand-written
layer. Generated files (`typescript/src/generated/`, and `python/tubebe/api/`, `python/tubebe/models/`,
`client.py`, `errors.py`, `types.py` and `events.py`) are replaced on every release: propose changes to them in an
issue rather than a pull request.

## Before you start

- For anything larger than a small fix, open an issue first so we can agree the approach.
- Security problems: do not open a public issue. E-mail security@tubebe.africa. We acknowledge reports within
  2 business days. See [SECURITY.md](SECURITY.md).
- Never include real credentials, keys or tokens, or real personal data. Use the sandbox and synthetic data only.

## Licence of your contribution

By submitting a contribution you agree that it is licensed under the Apache License 2.0, as section 5 of that
licence provides. You keep the copyright in your contribution. We do not ask you to sign a contributor licence
agreement.

If your employer or a client may have rights in your work, make sure you have their permission before you
contribute.

## Sign off every commit

We use the Developer Certificate of Origin (DCO), version 1.1, printed below and in [DCO](DCO). Adding a sign-off
line to a commit certifies that you wrote the contribution, or otherwise have the right to submit it, under the
project's licence. Every commit in a pull request must carry one:

```
Signed-off-by: Your Name <you@example.com>
```

Git adds it for you with the `-s` flag:

```
git commit -s -m "Add delivery-note mapping for Odoo"
```

Use your real name (no pseudonyms or anonymous contributions) and an e-mail address you control. The name and
address must match the commit author. An automated check blocks pull requests with unsigned commits. To fix a missing
sign-off on your last commit, run `git commit --amend -s`; for several commits, run `git rebase --signoff main`, then
push again.

```
Developer Certificate of Origin
Version 1.1

Copyright (C) 2004, 2006 The Linux Foundation and its contributors.

Everyone is permitted to copy and distribute verbatim copies of this
license document, but changing it is not allowed.


Developer's Certificate of Origin 1.1

By making a contribution to this project, I certify that:

(a) The contribution was created in whole or in part by me and I
    have the right to submit it under the open source license
    indicated in the file; or

(b) The contribution is based upon previous work that, to the best
    of my knowledge, is covered under an appropriate open source
    license and I have the right under that license to submit that
    work with modifications, whether created in whole or in part
    by me, under the same open source license (unless I am
    permitted to submit under a different license), as indicated
    in the file; or

(c) The contribution was provided directly to me by some other
    person who certified (a), (b) or (c) and I have not modified
    it.

(d) I understand and agree that this project and the contribution
    are public and that a record of the contribution (including all
    personal information I submit with it, including my sign-off) is
    maintained indefinitely and may be redistributed consistent with
    this project or the open source license(s) involved.
```

## Code from other sources

- Include third-party code only if its licence is on our allowed list (Apache-2.0, MIT, BSD-2-Clause, BSD-3-Clause,
  ISC, 0BSD, Zlib, BSL-1.0 or CC0-1.0). Keep its copyright and licence notices and add it to `THIRD_PARTY_NOTICES`.
- Do not include code under the GPL, AGPL, LGPL, SSPL, the Business Source Licence or any licence with
  non-commercial or field-of-use limits.
- Do not paste code whose source or licence you cannot identify, including from question-and-answer sites, unless it
  is trivial.

## AI-assisted contributions

You may use AI tools. You are responsible for everything you submit, and your sign-off certifies you have the right
to submit it. Review the output carefully, do not submit output you suspect reproduces someone else's code, and name
the tool in each affected commit:

```
Assisted-by: <tool name>
```

## Trade marks

The licence does not give you any right to use Tubebe's names or logos, or the "Built on Tubebe" and "Powered by
Tubebe" marks. Do not use them in the name of a fork or product. You may say, factually, that your software works
with Tubebe. Certification and the badges are available only through the Tubebe partner programme.

## Review and merging

Maintainers review every pull request and may ask for changes or decline it. Contributions must pass the tests and
the automated checks (sign-off, licence scan and secrets scan). Merging a contribution does not make you a Tubebe
partner and does not certify or endorse any product.

Every source file starts with the licence header:

```
Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
SPDX-License-Identifier: Apache-2.0
```

(as `//` comments in TypeScript and `#` comments in Python). `python3 tools/headers.py fix` adds it.

## Your personal information

Your name and e-mail address in your commits and sign-off become part of the project's public history. They are kept
permanently and may be redistributed with the code, as the DCO explains. Because the history of released code cannot
be rewritten, we cannot remove them from past commits, but we will stop any other use on request. Tubebe Transport
and Courier Services Ltd is the controller of this information. Our privacy notice is at
https://developers.tubebe.africa/privacy#contributors; privacy requests go to privacy@tubebe.africa.

## Conduct

Be respectful and constructive. Maintainers may edit or remove comments, commits, issues or pull requests that are
abusive or off-topic, and may block repeat offenders. Report conduct problems to
conduct@tubebe.africa.
