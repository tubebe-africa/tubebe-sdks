# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

CounterpartySummaryVerificationStatus = Literal[
    "pending", "restricted", "revoked", "suspended", "unverified", "verified"
]

COUNTERPARTY_SUMMARY_VERIFICATION_STATUS_VALUES: set[
    CounterpartySummaryVerificationStatus
] = {
    "pending",
    "restricted",
    "revoked",
    "suspended",
    "unverified",
    "verified",
}


def check_counterparty_summary_verification_status(
    value: str,
) -> CounterpartySummaryVerificationStatus:
    if value in COUNTERPARTY_SUMMARY_VERIFICATION_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(CounterpartySummaryVerificationStatus, value)
