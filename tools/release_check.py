# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
"""Release checks for the TypeScript, Python and Go SDKs and the connector SDKs (sdk/VERSIONING.md,
docs/developers/sdk-release.md).

  python3 sdk/release_check.py versions                       versions agree; a version that does not fit the
                                                              contract is a warning
  python3 sdk/release_check.py npm-pack <npm pack --json>     the npm package holds what it should and nothing else
  python3 sdk/release_check.py python-dist <dir>              the wheel and sdist in <dir> hold what they should
  python3 sdk/release_check.py workflow [<file>]              sdk-release.yml (or <file>, also verify-release.yml) stays locked, and
                                                              sdk-sync.yml keeps its gates and the private-only
                                                              guard (needs PyYAML)
  python3 sdk/release_check.py release --tag sdk-ts-v0.3.0    everything a release needs (the release workflow);
                                                              also sdk-py-v, sdk-connect-ts-v and sdk-connect-py-v
  python3 sdk/release_check.py release --tag go/v0.2.0        the same for the Go SDK (tagged in the public repository)
  python3 sdk/release_check.py release --tag verify/v0.1.0    the same for tubebe-verify (DS-538: versioned on its own,
                                                              not with the contract)

`npm-pack` and `python-dist` take `--release` to apply the release rules as well (no private marker, no licence
placeholder). Standard library only (Python 3.11 or later), except `workflow`. Nothing here talks to a registry or
reads a secret.

It runs here as sdk/release_check.py and, copied by sdk/release/assemble.py, as tools/release_check.py in the public
SDK repository, where the packages are at typescript/, python/, connect/ and connect-python/ and the contract is
contract/openapi.yaml.
"""
from __future__ import annotations

import json
import re
import sys
import tarfile
import tomllib
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if Path(__file__).resolve().parent.name == 'tools':   # the public SDK repository (sdk/release/assemble.py)
    TS, PY, GO, VERIFY = ROOT / 'typescript', ROOT / 'python', ROOT / 'go', ROOT / 'verify'
    CTS, CPY = ROOT / 'connect', ROOT / 'connect-python'
    CONTRACT = ROOT / 'contract' / 'openapi.yaml'
else:
    TS, PY, GO, VERIFY = ROOT / 'sdk' / 'typescript', ROOT / 'sdk' / 'python', ROOT / 'sdk' / 'go', ROOT / 'sdk' / 'verify'
    CTS, CPY = ROOT / 'sdk' / 'connect', ROOT / 'sdk' / 'connect-python'
    CONTRACT = ROOT / 'api' / 'openapi.yaml'
# The first public release (0.2.0) has no Go SDK in the public repository: there the Go checks apply once go/ is
# part of the release tree. Here sdk/go must exist.
HAS_GO = GO.is_dir() or Path(__file__).resolve().parent.name != 'tools'

LICENCE_PLACEHOLDER = 'TUBEBE-LICENCE-PLACEHOLDER'
PY_LICENCE_PLACEHOLDER = 'LicenseRef-Tubebe-Licence-Placeholder'
PRIVATE_CLASSIFIER = 'Private :: Do Not Upload'
# The Go module is released from the public SDK repository, where it lives in go/: Go requires the tag go/vX.Y.Z.
# tubebe-verify (DS-538) lives in verify/ there, so its tag is verify/vX.Y.Z.
# The connector SDKs (@tubebe/connect, tubebe-connect) are released from connect/ and connect-python/ there, on their
# own tags; their versions follow the contract like the API SDKs' (sdk/VERSIONING.md).
TAG_PREFIX = {'ts': 'sdk-ts-v', 'py': 'sdk-py-v', 'cts': 'sdk-connect-ts-v', 'cpy': 'sdk-connect-py-v', 'go': 'go/v',
              'verify': 'verify/v'}
# The npm packages and Python distributions: their directory, and what each package must hold.
NPM_PACKAGES = {'@tubebe/sdk': ('ts', ['dist/index.js', 'dist/index.d.ts', 'dist/generated/schema.d.ts']),
                '@tubebe/connect': ('cts', ['dist/index.js', 'dist/index.d.ts', 'dist/cli.js'])}
PY_DISTS = {'tubebe': ('py', 'tubebe', ['tubebe/__init__.py', 'tubebe/py.typed', 'tubebe/models/__init__.py',
                                        'tubebe/api/__init__.py'], True),
            'tubebe-connect': ('cpy', 'tubebe_connect', ['tubebe_connect/__init__.py', 'tubebe_connect/cli.py'], False)}
VERIFY_MODULE = 'developers.tubebe.africa/sdk/verify'

errors: list[str] = []
warnings: list[str] = []


def error(msg: str) -> None:
    errors.append(msg)


def warn(msg: str) -> None:
    warnings.append(msg)


def finish() -> None:
    for w in warnings:
        print(f'::warning::{w}')
    for e in errors:
        print(f'::error::{e}')
    if errors:
        raise SystemExit(f'release_check: {len(errors)} problem(s)')
    print('release_check: OK')


# --- versions -----------------------------------------------------------------------------------------------------

def contract_version() -> str:
    text = CONTRACT.read_text(encoding='utf-8')
    m = re.search(r'^info:\s*\n(?:^[ \t].*\n)*?^  version:\s*[\'"]?([^\'"\s#]+)', text, re.M)
    if not m:
        raise SystemExit(f'release_check: info.version not found in {CONTRACT.relative_to(ROOT).as_posix()}')
    return m.group(1)


def ts_versions() -> tuple[str, str | None]:
    pkg = json.loads((TS / 'package.json').read_text(encoding='utf-8'))
    m = re.search(r'^export const SDK_VERSION = "([^"]+)";', (TS / 'src' / 'client.ts').read_text(encoding='utf-8'), re.M)
    return pkg['version'], (m.group(1) if m else None)


def py_versions() -> tuple[str, str | None]:
    project = tomllib.loads((PY / 'pyproject.toml').read_text(encoding='utf-8'))['project']
    m = re.search(r'^__version__ = "([^"]+)"', (PY / 'tubebe' / '_connect.py').read_text(encoding='utf-8'), re.M)
    return project['version'], (m.group(1) if m else None)


def cts_version() -> str:
    """@tubebe/connect has no version constant: package.json is the one place."""
    return json.loads((CTS / 'package.json').read_text(encoding='utf-8'))['version']


def cpy_versions() -> tuple[str, str | None]:
    project = tomllib.loads((CPY / 'pyproject.toml').read_text(encoding='utf-8'))['project']
    m = re.search(r'^__version__ = "([^"]+)"', (CPY / 'tubebe_connect' / '__init__.py').read_text(encoding='utf-8'),
                  re.M)
    return project['version'], (m.group(1) if m else None)


def pkg_dir(sdk: str) -> Path:
    return {'ts': TS, 'py': PY, 'cts': CTS, 'cpy': CPY, 'go': GO}[sdk]


def go_version(module: Path | None = None) -> str | None:
    """A Go module has no package metadata: its version is the Version constant (sdk/go/version.go,
    sdk/verify/version.go)."""
    m = re.search(r'^const Version = "([^"]+)"', ((module or GO) / 'version.go').read_text(encoding='utf-8'), re.M)
    return m.group(1) if m else None


SEMVER = re.compile(r'^(\d+)\.(\d+)\.(\d+)(?:-[0-9A-Za-z-]+(?:\.[0-9A-Za-z-]+)*)?$')   # npm (SemVer 2.0.0)
PEP440 = re.compile(r'^(\d+)\.(\d+)\.(\d+)(?:(?:a|b|rc)\d+)?$')                          # PyPI (release or pre-release)


def fits_contract(sdk: str, contract: str, pattern: re.Pattern[str]) -> str | None:
    """None when the SDK version fits the contract version (sdk/VERSIONING.md), else why not."""
    s, c = pattern.match(sdk), SEMVER.match(contract)
    if not s:
        return f'{sdk} is not a valid version'
    if not c:
        return f'contract version {contract} is not MAJOR.MINOR.PATCH'
    if s.group(1, 2) != c.group(1, 2):
        return f'{sdk} does not share MAJOR.MINOR with contract {contract}'
    if int(s.group(3)) < int(c.group(3)):
        return f'{sdk} has a lower patch than contract {contract}'
    return None


def check_versions(strict: bool) -> dict[str, str]:
    contract = contract_version()
    ts, ts_const = ts_versions()
    py, py_const = py_versions()
    go = go_version() if HAS_GO else 'not released'
    if go is None:
        error('sdk/go/version.go: no `const Version = "X.Y.Z"`')
        go = ''
    if ts_const != ts:
        error(f'sdk/typescript: package.json version {ts} but SDK_VERSION in src/client.ts is {ts_const}')
    if py_const != py:
        error(f'sdk/python: pyproject.toml version {py} but __version__ in tubebe/_connect.py is {py_const}')
    cts = cts_version() if CTS.is_dir() else ''
    cpy, cpy_const = cpy_versions() if CPY.is_dir() else ('', '')
    if cpy_const != cpy:
        error(f'connect-python: pyproject.toml version {cpy} but __version__ in tubebe_connect/__init__.py is {cpy_const}')
    checked = [('@tubebe/sdk', ts, SEMVER, TS), ('tubebe (Python)', py, PEP440, PY)]
    if CTS.is_dir():
        checked.append(('@tubebe/connect', cts, SEMVER, CTS))
    if CPY.is_dir():
        checked.append(('tubebe-connect (Python)', cpy, PEP440, CPY))
    if HAS_GO:
        checked.append(('developers.tubebe.africa/sdk/go', go, SEMVER, GO))
    for name, version, pattern, path in checked:
        why = fits_contract(version, contract, pattern)
        if why:
            (error if strict else warn)(f'{name}: {why} (sdk/VERSIONING.md: bump the SDK version with the contract)')
        check_changelog(path / 'CHANGELOG.md', None)
    if VERIFY.is_dir():
        check_verify(None)
    print(f'contract {contract}; @tubebe/sdk {ts}; tubebe {py}; @tubebe/connect {cts or "-"}; '
          f'tubebe-connect {cpy or "-"}; Go {go}')
    return {'contract': contract, 'ts': ts, 'py': py, 'cts': cts, 'cpy': cpy, 'go': go}


HEADING = re.compile(r'^## \[(Unreleased|[0-9][0-9A-Za-z.\-]*)\](?: - (\d{4}-\d{2}-\d{2}))?\s*$')


def check_changelog(path: Path, release: str | None) -> None:
    """Keep a Changelog: `## [Unreleased]` first, then `## [X.Y.Z] - YYYY-MM-DD`, newest first."""
    rel = path.relative_to(ROOT).as_posix()
    if not path.is_file():
        error(f'{rel} is missing')
        return
    headings = [line for line in path.read_text(encoding='utf-8').splitlines() if line.startswith('## ')]
    if not headings or headings[0].strip() != '## [Unreleased]':
        error(f'{rel}: the first section must be "## [Unreleased]" (Keep a Changelog)')
    seen = []
    for h in headings:
        m = HEADING.match(h)
        if not m:
            error(f'{rel}: "{h}" is not "## [Unreleased]" or "## [X.Y.Z] - YYYY-MM-DD"')
            continue
        if m.group(1) != 'Unreleased':
            if not m.group(2):
                error(f'{rel}: "{h}" has no release date')
            seen.append(m.group(1))
    if release is not None and release not in seen:
        error(f'{rel}: no "## [{release}] - YYYY-MM-DD" section for the version being released')


# --- package contents ---------------------------------------------------------------------------------------------

FORBIDDEN = re.compile(r'(^|/)(\.env(\..*)?|.*\.pem|.*\.key|.*\.tgz|.*\.whl|node_modules|__pycache__|\.pytest_cache|'
                       r'\.mypy_cache|\.venv|tests?|examples|.*\.pyc|\.secrets?)(/|$)')


def check_licence_file(text: str, where: str, release: bool) -> None:
    if LICENCE_PLACEHOLDER in text:
        msg = f'{where}: LICENSE is the placeholder; the founder chooses the licence (docs/developers/sdk-release.md)'
        (error if release else warn)(msg)


def check_npm_pack(pack_json: Path, release: bool) -> None:
    info = json.loads(pack_json.read_text(encoding='utf-8'))
    info = info[0] if isinstance(info, list) else info
    files = sorted(f['path'] for f in info['files'])
    if info.get('name') not in NPM_PACKAGES:
        error(f"npm pack: {info.get('name')} is none of {', '.join(NPM_PACKAGES)}")
        return
    sdk, dist_required = NPM_PACKAGES[info['name']]
    here = pkg_dir(sdk)
    pkg = json.loads((here / 'package.json').read_text(encoding='utf-8'))
    if info.get('version') != pkg['version'] or info.get('name') != pkg['name']:
        error(f"npm pack: {info.get('name')}@{info.get('version')} is not {pkg['name']}@{pkg['version']}")
    allowed_root = {'package.json', 'README.md', 'CHANGELOG.md', 'LICENSE', 'NOTICE', 'THIRD_PARTY_NOTICES'}
    for f in files:
        if FORBIDDEN.search(f):
            error(f'npm pack: {f} must not be in the package')
        elif f not in allowed_root and not f.startswith('dist/'):
            error(f'npm pack: unexpected file {f} (only dist/ and {", ".join(sorted(allowed_root))})')
    required = allowed_root | set(dist_required)
    for f in sorted(required - set(files)):
        error(f'npm pack: {f} is missing')
    for f in files:
        if f.endswith('.js') and f[:-3] + '.d.ts' not in files:
            error(f'npm pack: {f} has no type declarations ({f[:-3]}.d.ts)')
    # Every target of the exports map and the top-level entry points is in the package.
    targets = {pkg.get('main'), pkg.get('types'), *(pkg.get('bin') or {}).values()}

    def walk(node: object) -> None:
        if isinstance(node, str):
            targets.add(node)
        elif isinstance(node, dict):
            for v in node.values():
                walk(v)
    walk(pkg.get('exports'))
    for t in sorted(x for x in targets if x):
        if t.removeprefix('./') not in files:
            error(f'npm pack: package.json points at {t}, which is not in the package')
    if not isinstance(pkg.get('exports'), dict) or 'types' not in pkg['exports'].get('.', {}):
        error('package.json: exports["."] must name its "types"')
    for key in ('repository', 'homepage', 'keywords', 'license', 'engines'):
        if not pkg.get(key):
            error(f'package.json: "{key}" is missing')
    check_licence_file((here / 'LICENSE').read_text(encoding='utf-8'), here.relative_to(ROOT).as_posix(), release)
    if release:
        if pkg.get('private'):
            error('package.json: "private": true is still set; the release PR removes it (docs/developers/sdk-release.md)')
        if pkg.get('license') in (None, 'UNLICENSED', 'SEE LICENSE IN LICENSE'):
            error(f'package.json: "license" is {pkg.get("license")!r}; set the chosen SPDX identifier')
    for dep, spec in (pkg.get('dependencies') or {}).items():
        if re.match(r'(file|link|git|https?):', str(spec)):
            error(f'package.json: dependency {dep} is {spec}, which a registry user cannot install')
    print(f'npm pack {info["name"]}: {len(files)} files, {sum(f["size"] for f in info["files"])} bytes unpacked')


def metadata_fields(text: str) -> dict[str, list[str]]:
    fields: dict[str, list[str]] = {}
    for line in text.split('\n\n', 1)[0].splitlines():
        if ': ' in line and not line.startswith(' '):
            k, v = line.split(': ', 1)
            fields.setdefault(k, []).append(v)
    return fields


def check_python_dist(dist: Path, release: bool) -> None:
    wheels, sdists = sorted(dist.glob('*.whl')), sorted(dist.glob('*.tar.gz'))
    if len(wheels) != 1 or len(sdists) != 1:
        error(f'python dist: expected one wheel and one sdist in {dist}, found {[p.name for p in wheels + sdists]}')
        return
    wheel, sdist = wheels[0], sdists[0]
    project = 'tubebe-connect' if wheel.name.startswith('tubebe_connect-') else 'tubebe'
    sdk, module, wheel_required, typed = PY_DISTS[project]
    version = (py_versions() if sdk == 'py' else cpy_versions())[0]
    norm = module   # the normalised distribution name in file names (PEP 625, PEP 427)
    if wheel.name != f'{norm}-{version}-py3-none-any.whl':
        error(f'python dist: wheel {wheel.name} is not {norm}-{version}-py3-none-any.whl')
    if sdist.name != f'{norm}-{version}.tar.gz':
        error(f'python dist: sdist {sdist.name} is not {norm}-{version}.tar.gz')

    info = f'{norm}-{version}.dist-info/'
    with zipfile.ZipFile(wheel) as z:
        names = z.namelist()
        metadata = z.read(info + 'METADATA').decode('utf-8') if info + 'METADATA' in names else ''
        licence = z.read(info + 'licenses/LICENSE').decode('utf-8') if info + 'licenses/LICENSE' in names else ''
    for n in names:
        if FORBIDDEN.search(n):
            error(f'wheel: {n} must not be in the wheel')
        elif not (n.startswith(f'{module}/') or n.startswith(info)):
            error(f'wheel: unexpected file {n}')
    for req in (*wheel_required, info + 'METADATA', info + 'licenses/LICENSE', info + 'licenses/NOTICE',
                info + 'licenses/THIRD_PARTY_NOTICES'):
        if req not in names:
            error(f'wheel: {req} is missing')

    fields = metadata_fields(metadata)
    for key in ('License-Expression', 'Requires-Python', 'Project-URL', 'Keywords', 'Summary'):
        if key not in fields:
            error(f'wheel METADATA: {key} is missing')
    if typed and 'Typing :: Typed' not in fields.get('Classifier', []):
        error('wheel METADATA: classifier "Typing :: Typed" is missing')
    check_licence_file(licence, 'wheel', release)
    private = PRIVATE_CLASSIFIER in fields.get('Classifier', [])
    if release:
        if private:
            error(f'pyproject.toml: classifier "{PRIVATE_CLASSIFIER}" is still set; the release PR removes it')
        if fields.get('License-Expression', [''])[0] == PY_LICENCE_PLACEHOLDER:
            error(f'pyproject.toml: license is {PY_LICENCE_PLACEHOLDER}; set the chosen SPDX identifier')

    prefix = f'{norm}-{version}/'
    allowed_root = {'pyproject.toml', 'PKG-INFO', 'README.md', 'CHANGELOG.md', 'LICENSE', 'NOTICE',
                    'THIRD_PARTY_NOTICES', '.gitignore'}
    with tarfile.open(sdist) as t:
        members = [m.name for m in t.getmembers() if m.isfile()]
    for n in members:
        rel = n.removeprefix(prefix)
        if not n.startswith(prefix):
            error(f'sdist: {n} is outside {prefix}')
        elif FORBIDDEN.search(rel):
            error(f'sdist: {rel} must not be in the sdist')
        elif rel not in allowed_root and not rel.startswith(f'{module}/'):
            error(f'sdist: unexpected file {rel}')
    for req in ('pyproject.toml', 'PKG-INFO', 'README.md', 'CHANGELOG.md', 'LICENSE', 'NOTICE', 'THIRD_PARTY_NOTICES',
                *([f'{module}/py.typed'] if typed else [])):
        if prefix + req not in members:
            error(f'sdist: {req} is missing')
    print(f'python dist {project}: wheel {len(names)} files, sdist {len(members)} files')


# --- the release workflow stays locked ----------------------------------------------------------------------------

GATE = "vars.SDK_PUBLISH_ENABLED == 'true'"
# The release workflows live in the public SDK repository only (it is the one repository npm and PyPI trust). Here they
# are kept under sdk/release/repo/ and copied there by the sync; this repository has no release workflow of its own.
RELEASE_WORKFLOW_DIR = (ROOT / '.github' / 'workflows' if Path(__file__).resolve().parent.name == 'tools'
                        else ROOT / 'sdk' / 'release' / 'repo' / '.github' / 'workflows')
PUBLISH_ENVIRONMENT = 'sdk-release'
# sdk-release.yml publishes the connector SDKs (sdk-connect-ts-v, sdk-connect-py-v) in their own environment: PyPI holds
# one pending trusted publisher per repository, workflow and environment (founder, 2026-12-16). Its publish jobs name
# the environment with exactly this expression, and nothing else.
CONNECT_ENVIRONMENT = 'sdk-release-connect'
PUBLISH_ENVIRONMENT_EXPR = ("${{ (needs.check.outputs.sdk == 'cts' || needs.check.outputs.sdk == 'cpy') && "
                            "'sdk-release-connect' || 'sdk-release' }}")
# The release workflows of the public SDK repository: the tags each runs on, and what counts as publishing there (a
# job that publishes runs in the sdk-release environment). tubebe-verify publishes nothing to a registry: its GitHub
# release is the publication, so that job waits for the approval.
RELEASE_WORKFLOWS = {
    'sdk-release.yml': (['sdk-connect-py-v*', 'sdk-connect-ts-v*', 'sdk-py-v*', 'sdk-ts-v*'],
                        ('npm publish', 'gh-action-pypi-publish')),
    'verify-release.yml': (['verify/v*'], ('gh release create',)),
}


def check_workflow(path: Path | None = None) -> None:
    """A release workflow (sdk-release.yml, verify-release.yml) runs only on its release tags, every job is gated on
    SDK_PUBLISH_ENABLED, every job that publishes runs in the sdk-release environment, and no job reads a repository
    secret."""
    import yaml  # PyYAML (sdk/requirements-release.txt)

    path = path or RELEASE_WORKFLOW_DIR / 'sdk-release.yml'
    text = path.read_text(encoding='utf-8')
    wf = yaml.safe_load(text)
    on = wf.get(True, wf.get('on'))  # YAML 1.1 reads the key `on` as True
    if path.name not in RELEASE_WORKFLOWS:
        error(f'{path.name}: not a release workflow ({", ".join(RELEASE_WORKFLOWS)})')
        return
    tags, publish_marks = RELEASE_WORKFLOWS[path.name]
    if not isinstance(on, dict) or set(on) != {'push'} or set(on['push']) != {'tags'} or \
            sorted(on['push']['tags']) != tags:
        error(f'{path.name}: must run only on push of the tags {" and ".join(tags)}')
    if wf.get('permissions') != {}:
        error(f'{path.name}: top-level permissions must be {{}} (each job asks for what it needs)')
    for name, job in wf.get('jobs', {}).items():
        if GATE not in str(job.get('if', '')):
            error(f'{path.name}: job {name} is not gated on {GATE}')
        steps = json.dumps(job.get('steps', []))
        publishes = any(m in steps for m in publish_marks)
        env = job.get('environment')
        env_name = env.get('name') if isinstance(env, dict) else env
        allowed_env = {PUBLISH_ENVIRONMENT} | ({PUBLISH_ENVIRONMENT_EXPR} if path.name == 'sdk-release.yml' else set())
        if publishes and env_name not in allowed_env:
            error(f'{path.name}: job {name} publishes outside the {PUBLISH_ENVIRONMENT} environment '
                  f'({CONNECT_ENVIRONMENT} for the connector SDKs)')
        if 'id-token' in (job.get('permissions') or {}) and not publishes and 'cosign' not in steps:
            error(f'{path.name}: job {name} asks for id-token without signing or publishing')
    # Trusted publishing only (founder, DS-656): no registry token, not even a one-time bootstrap token.
    for m in re.finditer(r'secrets\.([A-Za-z_]+)', text):
        error(f'{path.name}: reads secrets.{m.group(1)}; the release uses trusted publishing, not stored tokens')
    if re.search(r'NODE_AUTH_TOKEN|NPM_TOKEN|_authToken|PYPI_API_TOKEN|TWINE_PASSWORD|password:', text):
        error(f'{path.name}: names a registry token or password; npm and PyPI accept only trusted publishing (OIDC)')
    print(f'{path.name}: {len(wf.get("jobs", {}))} jobs, all gated on {GATE}')


SYNC_SECRET = 'TUBEBE_SDKS_DEPLOY_KEY'
# Automatic sync while tubebe-sdks is private (founder, 2026-11-08): on push to main when a release-tree input changes
# (these paths at least), unless SDK_AUTO_SYNC is 'false'; by hand only with SDK_PUBLISH_ENABLED. Before tubebe-sdks
# goes public the push trigger is removed (sdk/release/TUBEBE-SDKS-SETTINGS.md, step 7) and SYNC_EVENTS with it.
SYNC_EVENTS = {'workflow_dispatch', 'push'}
SYNC_PATHS = {'api/**', 'sdk/**', 'redocly.yaml', 'scripts/gen_sdks.sh', '.github/workflows/sdk-sync.yml'}
SYNC_CONDITION = ("github.ref == 'refs/heads/main' && ( "
                  f"(github.event_name == 'workflow_dispatch' && {GATE}) || "
                  "(github.event_name == 'push' && vars.SDK_AUTO_SYNC != 'false'))")
SYNC_GUARD_ID = 'private-guard'
SYNC_GUARD_URL = 'https://api.github.com/repos/${SDKS_REPOSITORY}'
SYNC_GUARD_MESSAGE = 'tubebe-sdks is public: automatic sync is off; release through the tagged release process.'


def check_sync_workflow(path: Path) -> None:
    """sdk-sync.yml (the release tree into the SDK repository): by hand only with SDK_PUBLISH_ENABLED, or on a push
    to main that changes a release-tree input unless SDK_AUTO_SYNC is 'false'; the first step refuses a push run
    unless an anonymous request finds the SDK repository private (fail-closed); one run at a time; the job runs in
    the sdk-release environment; nothing is pushed for an unchanged tree; no secret is read but the deploy key."""
    import yaml  # PyYAML (sdk/requirements-release.txt)

    text = path.read_text(encoding='utf-8')
    wf = yaml.safe_load(text)
    on = wf.get(True, wf.get('on'))
    if not isinstance(on, dict) or set(on) != SYNC_EVENTS:
        error(f'{path.name}: must run on workflow_dispatch (by hand) and push (to main) only')
        on = {}
    if on.get('workflow_dispatch'):
        error(f'{path.name}: workflow_dispatch must take no inputs')
    push = on.get('push')
    if push is not None:
        if not isinstance(push, dict) or set(push) != {'branches', 'paths'} or push.get('branches') != ['main']:
            error(f'{path.name}: push must be on branches [main] with paths, nothing else (no tags, no ignores)')
        elif missing := SYNC_PATHS - set(push.get('paths') or []):
            error(f'{path.name}: push paths must include {", ".join(sorted(missing))}')
    if wf.get('permissions') != {}:
        error(f'{path.name}: top-level permissions must be {{}}')
    if wf.get('concurrency') != {'group': 'sdk-sync', 'cancel-in-progress': False}:
        error(f'{path.name}: concurrency must be group sdk-sync with cancel-in-progress false (one sync at a time)')
    if not str((wf.get('env') or {}).get('SDKS_REPOSITORY', '')).endswith('/tubebe-sdks'):
        error(f'{path.name}: env.SDKS_REPOSITORY must name the tubebe-sdks repository')
    for name, job in wf.get('jobs', {}).items():
        if ' '.join(str(job.get('if', '')).split()) != SYNC_CONDITION:
            error(f'{path.name}: job {name} must have exactly the condition: {SYNC_CONDITION}')
        env = job.get('environment')
        if (env.get('name') if isinstance(env, dict) else env) != PUBLISH_ENVIRONMENT:
            error(f'{path.name}: job {name} does not run in the {PUBLISH_ENVIRONMENT} environment')
        if set(job.get('permissions') or {}) - {'contents'} or (job.get('permissions') or {}).get('contents') not in (None, 'read'):
            error(f'{path.name}: job {name} asks for more than contents: read (it pushes with the deploy key only)')
        steps = job.get('steps') or [{}]
        guard, run = steps[0], str(steps[0].get('run', ''))
        anonymous = not re.search(r'secrets\.|github\.token|GITHUB_TOKEN|Authorization', json.dumps(guard), re.I)
        fails_closed = re.search(r'"\$code" != 404\b', run) and re.search(r'"\$code" = 200\b', run)
        if guard.get('id') != SYNC_GUARD_ID or 'uses' in guard or 'curl' not in run or SYNC_GUARD_URL not in run or \
                SYNC_GUARD_MESSAGE not in run or not anonymous or not fails_closed:
            error(f'{path.name}: job {name}: the first step must be the private-only guard (id {SYNC_GUARD_ID}): an '
                  f'anonymous curl of {SYNC_GUARD_URL} that fails a push run on 200 ("{SYNC_GUARD_MESSAGE}") and on '
                  f'any answer but 404')
        pushes = [s for s in steps if 'git push' in str(s.get('run', ''))]
        if not pushes or any('git diff --cached --quiet' not in str(s['run']) for s in pushes):
            error(f'{path.name}: job {name} must skip the push when the tree is unchanged (git diff --cached --quiet)')
    for m in re.finditer(r'secrets\.([A-Za-z_]+)', text):
        if m.group(1) != SYNC_SECRET:
            error(f'{path.name}: reads secrets.{m.group(1)}; only {SYNC_SECRET} is allowed')
    print(f'{path.name}: {len(wf.get("jobs", {}))} jobs in {PUBLISH_ENVIRONMENT}; by hand gated on {GATE}; on push '
          f'to main unless SDK_AUTO_SYNC is false, behind the private-only guard')


# --- release ------------------------------------------------------------------------------------------------------

def check_verify(release: str | None) -> str:
    """tubebe-verify: its own SemVer (not the contract's), a changelog, the Apache-2.0 licence, the vanity module path,
    and no import of the platform. Returns the version."""
    rel = VERIFY.relative_to(ROOT).as_posix()
    version = go_version(VERIFY)
    if version is None or not SEMVER.match(version):
        error(f'{rel}/version.go: no `const Version = "X.Y.Z"`')
        version = ''
    mod = re.search(r'^module (\S+)', (VERIFY / 'go.mod').read_text(encoding='utf-8'), re.M)
    if not mod or mod.group(1) != VERIFY_MODULE:
        error(f'{rel}/go.mod: the module path must be {VERIFY_MODULE} (the vanity import path)')
    for f in sorted(VERIFY.rglob('*.go')) + [VERIFY / 'go.mod']:
        if 'github.com/AnditiOchieng/' in f.read_text(encoding='utf-8'):
            error(f'{f.relative_to(ROOT).as_posix()}: tubebe-verify must not import the platform')
    check_changelog(VERIFY / 'CHANGELOG.md', release)
    check_licence_file((VERIFY / 'LICENSE').read_text(encoding='utf-8'), rel, release is not None)
    return version


def check_release(tag: str) -> None:
    sdk = next((k for k, p in TAG_PREFIX.items() if tag.startswith(p)), None)
    if sdk is None:
        error(f'tag {tag} is none of ' + ', '.join(p + '<version>' for p in TAG_PREFIX.values()))
        return
    if sdk == 'verify':
        version = check_verify(tag.removeprefix(TAG_PREFIX['verify']))
        if tag != TAG_PREFIX['verify'] + version:
            error(f'tag {tag} does not name the module version {version} (expected {TAG_PREFIX["verify"] + version})')
        print(f'release {tag}: {VERIFY_MODULE} {version}')
        return
    versions = check_versions(strict=False)
    version = versions[sdk]
    if why := fits_contract(version, versions['contract'], PEP440 if sdk in ('py', 'cpy') else SEMVER):
        error(f'{tag}: {why} (sdk/VERSIONING.md)')
    if tag != TAG_PREFIX[sdk] + version:
        error(f'tag {tag} does not name the package version {version} (expected {TAG_PREFIX[sdk] + version})')
    path = pkg_dir(sdk)
    if not path.is_dir():
        error(f'{tag}: {path.relative_to(ROOT).as_posix()} is not in this tree')
        return
    check_changelog(path / 'CHANGELOG.md', version)
    check_licence_file((path / 'LICENSE').read_text(encoding='utf-8'), path.relative_to(ROOT).as_posix(), True)
    rel = path.relative_to(ROOT).as_posix()
    if sdk in ('ts', 'cts'):
        pkg = json.loads((path / 'package.json').read_text(encoding='utf-8'))
        if pkg.get('private'):
            error(f'{rel}/package.json: "private": true is still set; the release PR removes it')
        if pkg.get('license') in (None, 'UNLICENSED', 'SEE LICENSE IN LICENSE'):
            error(f'{rel}/package.json: "license" is {pkg.get("license")!r}; set the chosen SPDX identifier')
        for dep, spec in (pkg.get('dependencies') or {}).items():
            if re.match(r'(file|link|git|https?):', str(spec)):
                error(f'{rel}/package.json: dependency {dep} is {spec}, which a registry user cannot install')
    elif sdk in ('py', 'cpy'):
        project = tomllib.loads((path / 'pyproject.toml').read_text(encoding='utf-8'))['project']
        if PRIVATE_CLASSIFIER in project.get('classifiers', []):
            error(f'{rel}/pyproject.toml: classifier "{PRIVATE_CLASSIFIER}" is still set; the release PR removes it')
        if project.get('license') in (None, PY_LICENCE_PLACEHOLDER):
            error(f'{rel}/pyproject.toml: license is {project.get("license")}; set the chosen SPDX identifier')
    else:
        mod = re.search(r'^module (\S+)', (GO / 'go.mod').read_text(encoding='utf-8'), re.M)
        if not mod or mod.group(1) != 'developers.tubebe.africa/sdk/go':
            error('sdk/go/go.mod: the module path must be developers.tubebe.africa/sdk/go (the vanity import path)')
    package = {'ts': '@tubebe/sdk', 'py': 'tubebe', 'cts': '@tubebe/connect', 'cpy': 'tubebe-connect',
               'go': 'developers.tubebe.africa/sdk/go'}[sdk]
    print(f'release {tag}: {package} {version} from contract {versions["contract"]}')


def main(argv: list[str]) -> None:
    release = '--release' in argv
    args = [a for a in argv if a != '--release']
    if args[:1] == ['versions'] and len(args) == 1:
        check_versions(strict=release)
    elif args[:1] == ['npm-pack'] and len(args) == 2:
        check_npm_pack(Path(args[1]), release)
    elif args[:1] == ['python-dist'] and len(args) == 2:
        check_python_dist(Path(args[1]), release)
    elif args[:1] == ['workflow'] and len(args) in (1, 2):
        check_workflow(Path(args[1]) if len(args) == 2 else None)
        if len(args) == 1 and (verify := RELEASE_WORKFLOW_DIR / 'verify-release.yml').is_file():
            check_workflow(verify)
        sync = ROOT / '.github' / 'workflows' / 'sdk-sync.yml'
        if len(args) == 1 and sync.is_file():
            check_sync_workflow(sync)
    elif args[:2] == ['release', '--tag'] and len(args) == 3:
        check_release(args[2])
    else:
        raise SystemExit(__doc__)
    finish()


if __name__ == '__main__':
    main(sys.argv[1:])
