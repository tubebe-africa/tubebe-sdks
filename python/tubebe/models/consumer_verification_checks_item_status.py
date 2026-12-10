# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ConsumerVerificationChecksItemStatus = Literal["fail", "not_checked", "pass"]

CONSUMER_VERIFICATION_CHECKS_ITEM_STATUS_VALUES: set[
    ConsumerVerificationChecksItemStatus
] = {
    "fail",
    "not_checked",
    "pass",
}


def check_consumer_verification_checks_item_status(
    value: str,
) -> ConsumerVerificationChecksItemStatus:
    if value in CONSUMER_VERIFICATION_CHECKS_ITEM_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ConsumerVerificationChecksItemStatus, value)
