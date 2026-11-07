# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ETimsFiscalState = Literal[
    "accepted",
    "correction_required",
    "not_configured",
    "not_submitted",
    "queued",
    "rejected",
    "submitting",
    "unknown",
]

E_TIMS_FISCAL_STATE_VALUES: set[ETimsFiscalState] = {
    "accepted",
    "correction_required",
    "not_configured",
    "not_submitted",
    "queued",
    "rejected",
    "submitting",
    "unknown",
}


def check_e_tims_fiscal_state(value: str) -> ETimsFiscalState:
    if value in E_TIMS_FISCAL_STATE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ETimsFiscalState, value)
