# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
"""Licence scan of the SDKs' runtime dependencies.

  python3 sdk/release/licences.py check   [--release [--only ts|py|cts|cpy|verify]] --python <interpreter>
                                          [--npm sdk/typescript]
  python3 sdk/release/licences.py notices --python <interpreter> [--npm sdk/typescript] [--generator <interpreter>]
  python3 sdk/release/licences.py report  --python <interpreter> [--npm sdk/typescript]

--npm      the TypeScript package directory, after `npm ci`: its production dependency tree (`npm ls --omit=dev`).
--python   an interpreter whose environment has the Python SDKs installed (for example a venv after
           `pip install sdk/python sdk/connect-python`): the runtime requirements of `tubebe` and `tubebe-connect`,
           followed transitively, with markers evaluated for that interpreter.
--only     with --release: the component being released (the release tag's). A licence still waiting for a decision
           fails the release of that component only; for the others it stays a warning.

The connector SDKs are scanned too when their directories exist: @tubebe/connect (connect/, after `npm ci` there) and
tubebe-connect (connect-python/, installed in the --python environment).
--generator an interpreter with openapi-python-client installed (dist/.venv-gen): its MIT notice is added to the
           Python notices, because the generated client.py, errors.py and types.py follow its templates.

check     every dependency found is in REVIEWED below with the licence its metadata declares, its licence is on the
          allowed list (or approved: by counsel, or accepted by the founder and recorded below), and
          THIRD_PARTY_NOTICES names it. A licence still waiting for a decision is a warning, and an error with
          --release.
notices   (re)writes the THIRD_PARTY_NOTICES of typescript/, python/, connect/ and connect-python/ from the
          installed packages.
          verify/THIRD_PARTY_NOTICES (tubebe-verify, Go) is kept by hand; check reads every module verify/go.mod
          requires and holds it to the same rules (Go has no licence metadata, so REVIEWED is the declaration).
report    prints the licence report (Markdown table: package, version, declared, concluded, status).

Runs in this repository (sdk/release/licences.py) and, as tools/licences.py, in the public SDK repository.
Standard library only; nothing is downloaded.
"""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
BASE = HERE.parent if HERE.name == 'tools' else HERE.parent   # sdk/ here, the repository root there
TS_DIR = BASE / 'typescript'
PY_DIR = BASE / 'python'
VERIFY_DIR = BASE / 'verify'   # tubebe-verify (DS-538), Go
CONNECT_TS_DIR = BASE / 'connect'          # @tubebe/connect
CONNECT_PY_DIR = BASE / 'connect-python'   # tubebe-connect

# Counsel's allowed list and the licences that need counsel's written approval.
ALLOWED = {'Apache-2.0', 'MIT', 'BSD-2-Clause', 'BSD-3-Clause', 'ISC', '0BSD', 'Zlib', 'BSL-1.0', 'CC0-1.0'}
REVIEW = {'MPL-2.0', 'EPL-2.0', 'CC-BY-4.0', 'OFL-1.1'}

# Every runtime dependency, reviewed by hand: the licence its metadata declares (checked on every scan, so a change
# of licence in a new version fails until it is reviewed again), the SPDX licence concluded from the licence text,
# and, for a licence outside the allowed list, the decision: 'counsel' ('pending' until counsel approves it in
# writing), or 'accepted' when the founder accepted it on his own judgement (recorded with the decision number; that is
# not counsel's approval, and the report says so).
REVIEWED: dict[str, dict[str, str]] = {
    # npm (@tubebe/sdk): both exact-pinned in package.json.
    'npm:openapi-fetch': {'declared': 'MIT', 'concluded': 'MIT'},
    'npm:openapi-typescript-helpers': {'declared': 'MIT', 'concluded': 'MIT'},
    # npm (@tubebe/connect): its one runtime package is the peer dependency @tubebe/sdk, Tubebe's own (Apache-2.0).
    'npm:@tubebe/sdk': {'declared': 'Apache-2.0', 'concluded': 'Apache-2.0'},
    # PyPI (tubebe): ranges in pyproject.toml; the scan reads whatever version is installed.
    'py:httpx': {'declared': 'BSD-3-Clause', 'concluded': 'BSD-3-Clause'},
    'py:httpcore': {'declared': 'BSD-3-Clause', 'concluded': 'BSD-3-Clause'},
    'py:h11': {'declared': 'MIT', 'concluded': 'MIT'},
    'py:anyio': {'declared': 'MIT', 'concluded': 'MIT'},
    'py:sniffio': {'declared': 'MIT OR Apache-2.0', 'concluded': 'MIT OR Apache-2.0'},
    'py:idna': {'declared': 'BSD-3-Clause', 'concluded': 'BSD-3-Clause'},
    'py:attrs': {'declared': 'MIT', 'concluded': 'MIT'},
    'py:certifi': {'declared': 'MPL-2.0', 'concluded': 'MPL-2.0', 'counsel': 'pending',
                   'accepted': 'by the founder on his own judgement, DS-656 (2026-12-16)',
                   'note': 'Mozilla CA bundle; used unmodified as a separate package, never copied into the SDK'},
    'py:typing-extensions': {'declared': 'PSF-2.0', 'concluded': 'PSF-2.0', 'counsel': 'pending',
                             'accepted': 'by the founder on his own judgement, DS-656 (2026-12-16)',
                             'note': 'Python Software Foundation licence; used unmodified as a separate package'},
    'py:exceptiongroup': {'declared': 'MIT', 'concluded': 'MIT'},
    # Go (tubebe-verify): every module verify/go.mod requires, read from each module's LICENSE at the pinned version.
    # Compiled into the released binaries, so their licence texts travel with them (verify-release.yml).
    'go:github.com/fxamacker/cbor/v2': {'declared': 'MIT', 'concluded': 'MIT'},
    'go:github.com/x448/float16': {'declared': 'MIT', 'concluded': 'MIT'},
    'go:github.com/transparency-dev/merkle': {'declared': 'Apache-2.0', 'concluded': 'Apache-2.0'},
    'go:github.com/digitorus/pkcs7': {'declared': 'MIT', 'concluded': 'MIT'},
    'go:github.com/digitorus/timestamp': {'declared': 'BSD-2-Clause', 'concluded': 'BSD-2-Clause'},
    'go:github.com/veraison/go-cose': {'declared': 'MPL-2.0', 'concluded': 'MPL-2.0', 'counsel': 'pending',
                                       'note': 'COSE signatures; used unmodified, its source linked in '
                                               'THIRD_PARTY_NOTICES (MPL-2.0 section 3.2); same counsel point as certifi'},
}

PY_SCAN = r'''
import importlib.metadata as md, json, re, sys
try:
    from packaging.requirements import Requirement
except ImportError:
    from pip._vendor.packaging.requirements import Requirement  # every venv has pip
def reqs(dist):
    out = []
    for r in dist.requires or []:
        req = Requirement(r)
        if req.marker is None or req.marker.evaluate({"extra": ""}):
            out.append(req.name)
    return out
def norm(n): return re.sub(r"[-_.]+", "-", n).lower()
root = md.distribution(sys.argv[1])
seen, todo, found = set(), (reqs(root) if sys.argv[2] == "deps" else [sys.argv[1]]), []
while todo:
    n = norm(todo.pop(0))
    if n in seen:
        continue
    seen.add(n)
    d = md.distribution(n)
    m = d.metadata
    texts = {}
    for f in d.files or []:
        s = str(f).replace("\\", "/")
        base = s.rsplit("/", 1)[-1].upper()
        if ".dist-info/" in s and (base.startswith(("LICENSE", "LICENCE", "COPYING", "NOTICE", "AUTHORS")) or "/licenses/" in s):
            texts[s.split(".dist-info/", 1)[1]] = f.read_text(encoding="utf-8")
    urls = [u.split(",", 1)[1].strip() for u in m.get_all("Project-URL") or []
            if u.lower().startswith(("source", "homepage", "repository"))]
    found.append({"name": n, "version": d.version, "license_expression": m.get("License-Expression"),
                  "license": m.get("License"),
                  "classifiers": [c for c in m.get_all("Classifier") or [] if c.startswith("License ::")],
                  "home": m.get("Home-page") or (urls[0] if urls else None), "texts": texts})
    if sys.argv[2] == "deps":
        todo.extend(reqs(d))
print(json.dumps({"python": "%d.%d.%d" % sys.version_info[:3], "packages": found}))
'''


def py_declared(p: dict) -> str:
    if p.get('license_expression'):
        return p['license_expression']
    lic = (p.get('license') or '').strip()
    if lic and '\n' not in lic and len(lic) < 60:
        return lic
    return '; '.join(p.get('classifiers') or []) or 'UNKNOWN'


def scan_python(python: str, dist: str = 'tubebe', mode: str = 'deps') -> tuple[str, list[dict]]:
    out = subprocess.run([python, '-I', '-c', PY_SCAN, dist, mode], capture_output=True, text=True, encoding='utf-8')
    if out.returncode != 0:
        raise SystemExit(f'licences: scanning {python} failed:\n{out.stderr}')
    data = json.loads(out.stdout)
    pkgs = [{'key': f"py:{p['name']}", 'name': p['name'], 'version': p['version'], 'declared': py_declared(p),
             'home': p.get('home') or f"https://pypi.org/project/{p['name']}/", 'texts': p['texts']}
            for p in data['packages']]
    return data['python'], sorted(pkgs, key=lambda p: p['name'])


def scan_npm(pkg_dir: Path) -> list[dict]:
    out = subprocess.run('npm ls --omit=dev --all --json --long', cwd=pkg_dir, shell=True, capture_output=True,
                         text=True, encoding='utf-8')
    tree = json.loads(out.stdout or '{}')
    if not tree.get('dependencies') and json.loads((pkg_dir / 'package.json').read_text(encoding='utf-8')).get('dependencies'):
        raise SystemExit(f'licences: npm ls found no installed dependencies in {pkg_dir}: run npm ci first\n{out.stderr}')
    found: dict[str, dict] = {}

    def walk(node: dict) -> None:
        for name, dep in (node.get('dependencies') or {}).items():
            if dep.get('missing') or not dep.get('path'):
                raise SystemExit(f'licences: {name} is not installed in {pkg_dir}: run npm ci first')
            if name not in found:
                path = Path(dep['path'])
                meta = json.loads((path / 'package.json').read_text(encoding='utf-8'))
                lic = meta.get('license')
                lic = lic.get('type') if isinstance(lic, dict) else lic
                texts = {f.name: f.read_text(encoding='utf-8') for f in sorted(path.iterdir())
                         if f.is_file() and f.name.upper().startswith(('LICENSE', 'LICENCE', 'COPYING', 'NOTICE'))}
                repo = meta.get('repository')
                repo = repo.get('url') if isinstance(repo, dict) else repo
                found[name] = {'key': f'npm:{name}', 'name': name, 'version': dep.get('version'),
                               'declared': lic or 'UNKNOWN', 'home': meta.get('homepage') or repo or
                               f'https://www.npmjs.com/package/{name}', 'texts': texts}
            walk(dep)
    walk(tree)
    return sorted(found.values(), key=lambda p: p['name'])


def scan_go(module_dir: Path) -> list[dict]:
    """Every module go.mod requires (direct and indirect), at its pinned version. Go modules carry no licence
    metadata: REVIEWED is the declaration, so a new module fails until it is reviewed."""
    gomod = module_dir / 'go.mod'
    if not gomod.is_file():
        return []
    found, block = [], False
    for line in gomod.read_text(encoding='utf-8').splitlines():
        line = line.split('//')[0].strip()
        if line == 'require (':
            block = True
            continue
        if block and line == ')':
            block = False
            continue
        if line.startswith('require '):
            line = line[len('require '):].strip()
        elif not block:
            continue
        if len(parts := line.split()) == 2:
            key = f'go:{parts[0]}'
            found.append({'key': key, 'name': parts[0], 'version': parts[1],
                          'declared': REVIEWED.get(key, {}).get('declared', '?'), 'home': f'https://{parts[0]}',
                          'texts': {}})
    return sorted(found, key=lambda p: p['name'])


def status(p: dict) -> tuple[str, str]:
    """(status, why): allowed, review (counsel pending or approved), or error."""
    r = REVIEWED.get(p['key'])
    if r is None:
        return 'error', f"{p['key']} {p['version']} ({p['declared']}) has not been reviewed: add it to REVIEWED"
    if r['declared'] != p['declared']:
        return 'error', f"{p['key']} {p['version']} now declares {p['declared']!r}, reviewed as {r['declared']!r}"
    parts = [x.strip() for x in r['concluded'].split(' OR ')]
    if any(x in ALLOWED for x in parts):
        return 'allowed', r['concluded']
    if r.get('counsel', 'pending') != 'pending':
        return 'approved', f"{r['concluded']}: counsel {r['counsel']}"
    if r.get('accepted'):
        return 'accepted', f"{r['concluded']}: accepted {r['accepted']}"
    kind = 'review list' if any(x in REVIEW for x in parts) else 'not on any list'
    return 'counsel', f"{r['concluded']} ({kind}): needs counsel's written approval or the founder's recorded decision"


def notices_text(title: str, pkgs: list[dict], generator: dict | None) -> str:
    lines = [
        f'THIRD-PARTY NOTICES: {title}',
        '',
        'This package depends on the third-party packages below. They are not copied into this package: your package',
        'manager installs them from their own distributions, under their own licences. Their notices are reproduced',
        'here as their licences ask. The version is the one scanned when this file was generated; any version the',
        "package's dependency range allows may be installed.",
        '',
    ]
    for p in pkgs:
        r = REVIEWED.get(p['key'], {})
        lines += ['=' * 100, f"{p['name']} {p['version']}", f"Licence: {r.get('concluded', p['declared'])}",
                  f"Source: {p['home']}"]
        if r.get('note'):
            lines.append(f"Note: {r['note']}")
        lines.append('-' * 100)
        if p['texts']:
            for name, text in sorted(p['texts'].items()):
                if len(p['texts']) > 1:
                    lines += [f'[{name}]', '']
                lines += [text.strip().replace('\r\n', '\n'), '']
        else:
            lines += ['(The package ships no licence file; its metadata declares the licence above.)', '']
    if generator:
        lines += ['=' * 100, 'GENERATED CODE', '',
                  'tubebe/client.py, tubebe/errors.py and tubebe/types.py, and the structure of tubebe/api/ and',
                  f"tubebe/models/, are generated by {generator['name']} {generator['version']} from its templates.",
                  'Its notice:', '-' * 100]
        for _, text in sorted(generator['texts'].items()):
            lines += [text.strip().replace('\r\n', '\n'), '']
    return '\n'.join(lines).rstrip() + '\n'


def notices_none(title: str, extra: str) -> str:
    return '\n'.join([f'THIRD-PARTY NOTICES: {title}', '',
                      'This package has no third-party runtime dependency. ' + extra, '']).rstrip() + '\n'


def parse(argv: list[str]) -> tuple[str, dict[str, str], bool]:
    if not argv or argv[0] not in ('check', 'notices', 'report'):
        raise SystemExit(__doc__)
    opts: dict[str, str] = {}
    release = False
    it = iter(argv[1:])
    for a in it:
        if a == '--release':
            release = True
        elif a in ('--python', '--npm', '--generator', '--only'):
            opts[a[2:]] = next(it, '')
        else:
            raise SystemExit(__doc__)
    if 'python' not in opts:
        raise SystemExit('licences: --python <interpreter with the Python SDK installed> is required')
    return argv[0], opts, release


def main(argv: list[str]) -> None:
    cmd, opts, release = parse(argv)
    only = opts.get('only')
    if only not in (None, 'ts', 'py', 'cts', 'cpy', 'verify'):
        raise SystemExit('licences: --only is one of ts, py, cts, cpy, verify')
    npm = scan_npm(Path(opts.get('npm', TS_DIR)))
    pyver, py = scan_python(opts['python'])
    components = [('ts', '@tubebe/sdk', npm, TS_DIR / 'THIRD_PARTY_NOTICES'),
                  ('py', 'tubebe (Python)', py, PY_DIR / 'THIRD_PARTY_NOTICES')]
    cnpm: list[dict] = []
    cpy: list[dict] = []
    if CONNECT_TS_DIR.is_dir():
        cnpm = scan_npm(CONNECT_TS_DIR)
        components.append(('cts', '@tubebe/connect', cnpm, CONNECT_TS_DIR / 'THIRD_PARTY_NOTICES'))
    if CONNECT_PY_DIR.is_dir():
        cpy = [p for p in scan_python(opts['python'], 'tubebe-connect')[1]]
        components.append(('cpy', 'tubebe-connect (Python)', cpy, CONNECT_PY_DIR / 'THIRD_PARTY_NOTICES'))
    components.append(('verify', 'tubebe-verify (Go)', scan_go(VERIFY_DIR), VERIFY_DIR / 'THIRD_PARTY_NOTICES'))
    errors: list[str] = []
    warnings: list[str] = []
    rows = []
    for key, title, pkgs, notices in components:
        text = notices.read_text(encoding='utf-8') if notices.is_file() else ''
        if cmd == 'check' and not notices.is_file():
            errors.append(f'{title}: THIRD_PARTY_NOTICES is missing: run licences.py notices')
        for p in pkgs:
            st, why = status(p)
            rows.append((title, p, st, why))
            if st == 'error':
                errors.append(why)
            elif st == 'counsel':
                fails = release and (only is None or only == key)
                (errors if fails else warnings).append(f"{title}: {p['name']} {p['version']}: {why}")
            if cmd == 'check' and f"\n{p['name']} " not in text:
                errors.append(f"{notices.relative_to(BASE.parent if HERE.name != 'tools' else BASE).as_posix()} "
                              f"does not list {p['name']}: run licences.py notices")
    if cmd == 'notices':
        generator = None
        if opts.get('generator'):
            generator = scan_python(opts['generator'], 'openapi-python-client', 'self')[1][0]
        (TS_DIR / 'THIRD_PARTY_NOTICES').write_text(notices_text('@tubebe/sdk (TypeScript)', npm, None),
                                                   encoding='utf-8', newline='\n')
        (PY_DIR / 'THIRD_PARTY_NOTICES').write_text(notices_text('tubebe (Python)', py, generator),
                                                   encoding='utf-8', newline='\n')
        if CONNECT_TS_DIR.is_dir():
            text = notices_text('@tubebe/connect (TypeScript)', cnpm, None) if cnpm else notices_none(
                '@tubebe/connect (TypeScript)', 'Its peer dependency @tubebe/sdk (Apache-2.0, Tubebe) carries its own '
                'notices.')
            (CONNECT_TS_DIR / 'THIRD_PARTY_NOTICES').write_text(text, encoding='utf-8', newline='\n')
        if CONNECT_PY_DIR.is_dir():
            text = notices_text('tubebe-connect (Python)', cpy, None) if cpy else notices_none(
                'tubebe-connect (Python)', 'The optional extra "api" installs the tubebe SDK (Apache-2.0, Tubebe), '
                'which carries its own notices.')
            (CONNECT_PY_DIR / 'THIRD_PARTY_NOTICES').write_text(text, encoding='utf-8', newline='\n')
        print(f'licences: wrote THIRD_PARTY_NOTICES for {len(npm)} npm and {len(py)} Python packages')
    if cmd == 'report':
        print(f'| SDK | Package | Version | Declared | Concluded | Status |\n|---|---|---|---|---|---|')
        for title, p, st, why in rows:
            concluded = REVIEWED.get(p['key'], {}).get('concluded', '?')
            print(f"| {title} | {p['name']} | {p['version']} | {p['declared']} | {concluded} | {st}"
                  f"{': ' + why if st not in ('allowed',) else ''} |")
        for key, title, pkgs, _ in components:
            if not pkgs:
                print(f'| {title} | (no third-party runtime dependency) | | | | |')
        print(f'\nPython runtime scanned: {pyver}')
    for w in warnings:
        print(f'::warning::{w}')
    for e in errors:
        print(f'::error::{e}')
    if errors:
        raise SystemExit(f'licences: {len(errors)} problem(s)')
    print(f'licences: OK ({len(npm) + len(cnpm)} npm, {len(py) + len(cpy)} Python runtime packages; '
          f'{len(warnings)} awaiting a decision)')


if __name__ == '__main__':
    main(sys.argv[1:])
