# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ConnectorReadinessState = Literal[
    "certification_pending",
    "certified",
    "contract_tested",
    "integration_tested",
    "live_validated",
    "retired",
    "vendor_sandbox_run",
]

CONNECTOR_READINESS_STATE_VALUES: set[ConnectorReadinessState] = {
    "certification_pending",
    "certified",
    "contract_tested",
    "integration_tested",
    "live_validated",
    "retired",
    "vendor_sandbox_run",
}


def check_connector_readiness_state(value: str) -> ConnectorReadinessState:
    if value in CONNECTOR_READINESS_STATE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ConnectorReadinessState, value)
