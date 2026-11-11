# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ConnectorReadinessEvidenceItemKind = Literal[
    "ci_integration_run", "contract_tests", "customer_system_run", "vendor_sandbox_run"
]

CONNECTOR_READINESS_EVIDENCE_ITEM_KIND_VALUES: set[
    ConnectorReadinessEvidenceItemKind
] = {
    "ci_integration_run",
    "contract_tests",
    "customer_system_run",
    "vendor_sandbox_run",
}


def check_connector_readiness_evidence_item_kind(
    value: str,
) -> ConnectorReadinessEvidenceItemKind:
    if value in CONNECTOR_READINESS_EVIDENCE_ITEM_KIND_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ConnectorReadinessEvidenceItemKind, value)
