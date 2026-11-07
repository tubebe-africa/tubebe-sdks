# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
"""Developer Certificate of Origin check (CONTRIBUTING.md, "Sign off every commit"; pre-release checklist I3).

  python3 tools/dco_check.py <base> <head>

Every commit in <base>..<head> that is not a merge must carry a `Signed-off-by: Name <e-mail>` trailer whose name and
e-mail are the commit author's. Run by the public SDK repository's checks workflow on every pull request. Standard
library only.
"""
from __future__ import annotations

import re
import subprocess
import sys

SIGNOFF = re.compile(r'^Signed-off-by:\s*(.+?)\s*<([^<>\s]+)>\s*$', re.M | re.I)


def commits(base: str, head: str) -> list[tuple[str, str, str, str]]:
    out = subprocess.run(['git', 'log', '--no-merges', '--format=%H%x1f%an%x1f%ae%x1f%B%x1e', f'{base}..{head}'],
                         capture_output=True, text=True, encoding='utf-8', check=True).stdout
    result = []
    for rec in out.split('\x1e'):
        rec = rec.strip('\n')
        if rec:
            sha, name, email, body = rec.split('\x1f', 3)
            result.append((sha, name, email, body))
    return result


def main(argv: list[str]) -> None:
    if len(argv) != 2:
        raise SystemExit(__doc__)
    found = commits(argv[0], argv[1])
    bad = []
    for sha, name, email, body in found:
        signoffs = [(n.strip(), e.strip().lower()) for n, e in SIGNOFF.findall(body)]
        if (name.strip(), email.strip().lower()) not in signoffs:
            why = 'no Signed-off-by line' if not signoffs else \
                f'Signed-off-by {signoffs} does not match the author {name} <{email}>'
            bad.append(f'{sha[:12]}: {why}')
    for b in bad:
        print(f'::error::{b}')
    if bad:
        raise SystemExit(f'dco: {len(bad)} of {len(found)} commits are not signed off (git commit -s; '
                         'git rebase --signoff main for several)')
    print(f'dco: OK, {len(found)} commits signed off by their authors')


if __name__ == '__main__':
    main(sys.argv[1:])
