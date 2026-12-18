# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
"""The licence header in every SDK source file (Part 4 of the Open-Source Contribution Policy).

  python3 sdk/release/headers.py check     fail when a source file of the released SDKs lacks the header
  python3 sdk/release/headers.py fix       add the header where it is missing (scripts/gen_sdks.sh runs this after
                                           the generators, so regenerated files keep it)

The header is the one in Part 4 of the Open-Source Contribution Policy:

  Copyright [YEAR] Tubebe Transport and Courier Services Ltd and contributors
  SPDX-License-Identifier: Apache-2.0

as the first two lines (after a `#!` line, if any), commented for the language. Source files are the TypeScript,
JavaScript, Python and Go (verify/, tubebe-verify) files of the released components, the connector SDKs (connect/,
connect-python/) included. It runs in this repository (sdk/...) and, copied to tools/headers.py, in the public SDK
repository (typescript/, python/, connect/, connect-python/, tools/ at its root). Standard library only.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

YEAR = 2026
OWNER = 'Tubebe Transport and Courier Services Ltd and contributors'
SPDX = 'SPDX-License-Identifier: Apache-2.0'
COMMENT = {'.ts': '//', '.mts': '//', '.js': '//', '.mjs': '//', '.py': '#', '.go': '//'}
HEADER = re.compile(r'^(//|#) Copyright 20\d\d(-20\d\d)? ' + re.escape(OWNER) + r'\n\1 ' + re.escape(SPDX) + r'\n')

HERE = Path(__file__).resolve().parent
if HERE.name == 'tools':             # the public SDK repository: tools/headers.py
    ROOT = BASE = HERE.parent
    TOOLS = [HERE]
else:                                # this repository: sdk/release/headers.py
    ROOT = HERE.parent.parent
    BASE = ROOT / 'sdk'
    TOOLS = [BASE / 'release', BASE / 'release_check.py']
SOURCES = [BASE / 'typescript' / d for d in ('src', 'test', 'examples')] + \
          [BASE / 'python' / d for d in ('tubebe', 'tests', 'examples')] + \
          [BASE / 'connect' / d for d in ('src', 'test')] + \
          [BASE / 'connect-python' / d for d in ('tubebe_connect', 'tests')] + [BASE / 'verify'] + TOOLS
SKIP = re.compile(r'(^|/)(node_modules|dist|__pycache__|\.venv[^/]*|\.mypy_cache|\.pytest_cache)(/|$)')


def source_files() -> list[Path]:
    files: list[Path] = []
    for s in SOURCES:
        candidates = [s] if s.is_file() else sorted(s.rglob('*')) if s.is_dir() else []
        for p in candidates:
            rel = p.relative_to(ROOT).as_posix()
            if p.is_file() and p.suffix in COMMENT and not SKIP.search(rel):
                files.append(p)
    return files


def split_shebang(text: str) -> tuple[str, str]:
    if text.startswith('#!'):
        first, _, rest = text.partition('\n')
        return first + '\n', rest
    return '', text


def has_header(path: Path) -> bool:
    _, body = split_shebang(path.read_text(encoding='utf-8'))
    return bool(HEADER.match(body))


def add_header(path: Path) -> bool:
    text = path.read_text(encoding='utf-8')
    shebang, body = split_shebang(text)
    if HEADER.match(body):
        return False
    c = COMMENT[path.suffix]
    path.write_text(f'{shebang}{c} Copyright {YEAR} {OWNER}\n{c} {SPDX}\n{body}', encoding='utf-8', newline='\n')
    return True


def main(argv: list[str]) -> None:
    if argv not in (['check'], ['fix']):
        raise SystemExit(__doc__)
    files = source_files()
    if not files:
        raise SystemExit('headers: no source files found')
    if argv == ['fix']:
        added = [p for p in files if add_header(p)]
        print(f'headers: {len(files)} source files, header added to {len(added)}')
        return
    missing = [p.relative_to(ROOT).as_posix() for p in files if not has_header(p)]
    for m in missing:
        print(f'::error file={m}::no licence header (Copyright {YEAR} {OWNER} / {SPDX}): '
              'run python3 sdk/release/headers.py fix')
    if missing:
        raise SystemExit(f'headers: {len(missing)} of {len(files)} source files have no licence header')
    print(f'headers: OK, {len(files)} source files carry the licence header')


if __name__ == '__main__':
    main(sys.argv[1:])
