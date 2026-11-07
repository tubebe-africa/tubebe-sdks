# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

EInvoiceState = Literal[
    "accepted",
    "correction_required",
    "not_submitted",
    "queued",
    "rejected",
    "submitting",
    "unknown",
]

E_INVOICE_STATE_VALUES: set[EInvoiceState] = {
    "accepted",
    "correction_required",
    "not_submitted",
    "queued",
    "rejected",
    "submitting",
    "unknown",
}


def check_e_invoice_state(value: str) -> EInvoiceState:
    if value in E_INVOICE_STATE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(EInvoiceState, value)
