# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

BillingExemptionReason = Literal["internal", "sponsored", "synthetic"]

BILLING_EXEMPTION_REASON_VALUES: set[BillingExemptionReason] = {
    "internal",
    "sponsored",
    "synthetic",
}


def check_billing_exemption_reason(value: str) -> BillingExemptionReason:
    if value in BILLING_EXEMPTION_REASON_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(BillingExemptionReason, value)
