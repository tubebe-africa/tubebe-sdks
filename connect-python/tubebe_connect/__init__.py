# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
"""tubebe-connect: the Tubebe connector SDK for Python (the Python edition of @tubebe/connect).

The published adapter contract (``Adapter``), the mapping engine for ``tubebe.mapping/1`` templates with its fixture
runner, the mapping runtime, the sync runner over the /events log and the source system's own cursors (recording
every message and attempt on Tubebe when asked), idempotency keys, the durable store, the stock-of-record check, the
capability manifest (``tubebe.connector/1``) and the ``tubebe-connect`` command line. Sandbox only: the runner stops
where the connector kit is off.
"""

from .connect import (Adapter, ConnectorStopped, FileStore, Gateway, IntegrationProblem, MemoryStore, ProblemDetail, RunContext, Runner,
                      RunReport, Store, TransientProblem, classify, empty_state, idempotency_key, operation_id, problem, sha256_hex,
                      stock_authority)
from .fixtures import TemplateReport, diff_json, run_dir
from .manifest import FORMAT as MANIFEST_FORMAT
from .manifest import validate as validate_manifest
from .mapping import FORMAT as MAPPING_FORMAT
from .mapping import Engine, InvalidTemplateError, JsonNumber, RefusedError, Registry, Result, Template, builtins, dumps, is_critical, parse_json
from .runtime import MappingRuntime

__version__ = "0.3.0"

__all__ = ["Adapter", "ConnectorStopped", "Engine", "FileStore", "Gateway", "IntegrationProblem", "InvalidTemplateError", "JsonNumber",
           "MANIFEST_FORMAT", "MAPPING_FORMAT", "MappingRuntime", "MemoryStore", "ProblemDetail", "RefusedError", "Registry", "Result", "RunContext",
           "RunReport", "Runner", "Store", "Template", "TemplateReport", "TransientProblem", "builtins", "classify", "diff_json", "dumps",
           "empty_state", "idempotency_key", "is_critical", "operation_id", "parse_json", "problem", "run_dir", "sha256_hex", "stock_authority",
           "validate_manifest"]
