# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ApprovalAction = Literal[
    "approval_policy.update",
    "invoice.issue",
    "payment.cash_declare",
    "payment.confirm_receipt",
    "payment.create",
    "payment_destination.change",
    "payment_destination.create",
    "payment_instruction.create",
    "trading_terms.create",
    "trading_terms.end",
    "trading_terms.update",
    "webhook_endpoint.create",
    "webhook_endpoint.delete",
    "webhook_endpoint.update",
]

APPROVAL_ACTION_VALUES: set[ApprovalAction] = {
    "approval_policy.update",
    "invoice.issue",
    "payment.cash_declare",
    "payment.confirm_receipt",
    "payment.create",
    "payment_destination.change",
    "payment_destination.create",
    "payment_instruction.create",
    "trading_terms.create",
    "trading_terms.end",
    "trading_terms.update",
    "webhook_endpoint.create",
    "webhook_endpoint.delete",
    "webhook_endpoint.update",
}


def check_approval_action(value: str) -> ApprovalAction:
    if value in APPROVAL_ACTION_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ApprovalAction, value)
