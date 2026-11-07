# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

EInvoiceNextAction = Literal[
    "none",
    "submit_through_your_own_etims_solution",
    "void_and_reissue_corrected_invoice",
    "wait",
    "wait_for_reconciliation",
]

E_INVOICE_NEXT_ACTION_VALUES: set[EInvoiceNextAction] = {
    "none",
    "submit_through_your_own_etims_solution",
    "void_and_reissue_corrected_invoice",
    "wait",
    "wait_for_reconciliation",
}


def check_e_invoice_next_action(value: str) -> EInvoiceNextAction:
    if value in E_INVOICE_NEXT_ACTION_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(EInvoiceNextAction, value)
