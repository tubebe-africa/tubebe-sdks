# tubebe-connect (Python)

The Tubebe connector SDK for Python 3.11 and later: the Python edition of [`@tubebe/connect`](../connect). It
follows the same adapter contract, gives the same mapping results and keeps the same rules as the TypeScript
package. Use it for connectors to systems whose ecosystem is Python, such as Odoo modules and ERPNext/Frappe apps.

The runner stops wherever the connector kit (`connector_kit_enabled`) is off. The mapping engine, fixture runner,
manifest check and command line use only the standard library. The gateway calls the API through the
[`tubebe`](../python) SDK, installed with the `api` extra:

```bash
pip install "tubebe-connect[api]"        # or: pip install tubebe-connect   (mapping, fixtures and manifest only)
```

| Module | What it does |
|---|---|
| `mapping.py` | The engine for `tubebe.mapping/1` templates. It is the same engine as the API's (Go) and `@tubebe/connect`'s (TypeScript): the tests run the Go engine's fixtures. Numbers are kept as written, decimals are exact, and output keys are sorted. |
| `fixtures.py` | The fixture runner: templates are tested by their fixtures (layout `<system>/<object>/<in\|out>/<version>/`). |
| `runtime.py` | `MappingRuntime`: a template loads only after its fixtures pass and is found by exact version. A refusal becomes an `IntegrationProblem`. |
| `connect.py` | The adapter contract (`Adapter`), the `Runner`, the `Gateway` (which adds `Tubebe-Connection` and a derived `Idempotency-Key`, applies the kit gate and classifies problems), idempotency keys, `MemoryStore` and `FileStore`, and `stock_authority`. The runner applies `/events` from its cursor and pulls each source kind from its cursor. Permanent problems are reported once; transient ones are retried, then dead-lettered. With `record_messages=True`, every message and attempt is recorded on Tubebe (`/v1/integration-messages`), which dead-letters on the final attempt itself, and replays requested on Tubebe run again. |
| `manifest.py` | The capability manifest (`tubebe.connector/1`), checked by the API catalogue's rules. |
| `cli.py` | `tubebe-connect init <system>` writes an adapter, a draft manifest, one template with a fixture and a test. `tubebe-connect test [templates]` runs the fixtures and shows coverage and certification. `tubebe-connect manifest [file]` checks a manifest. |

```bash
tubebe-connect init acme-erp --dir connectors/acme-erp --system-type erp
cd connectors/acme-erp && python -m unittest discover tests
tubebe-connect test templates
tubebe-connect manifest manifest.json
```

The names follow the TypeScript package in Python style: `apply_event`, `pull_kinds`, `record_write` and so on.

Run the tests (no network): `python -m unittest discover -s sdk/connect-python/tests`.

The engine has the hooks the UBL 2.1 renderings use: `local_date`, `order_response_lines`, `number_lines`,
`difference` and `if_present`. `local_date` reads the zone database through `zoneinfo`. Linux and macOS ship that
database; on Windows install the `tzdata` package. The UBL XML renderer itself is in Go and in `@tubebe/connect`; a
Python edition of it is not written yet.
