# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ConnectorReadinessEvidenceItemScope = Literal["read_only", "read_write"]

CONNECTOR_READINESS_EVIDENCE_ITEM_SCOPE_VALUES: set[
    ConnectorReadinessEvidenceItemScope
] = {
    "read_only",
    "read_write",
}


def check_connector_readiness_evidence_item_scope(
    value: str,
) -> ConnectorReadinessEvidenceItemScope:
    if value in CONNECTOR_READINESS_EVIDENCE_ITEM_SCOPE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ConnectorReadinessEvidenceItemScope, value)
