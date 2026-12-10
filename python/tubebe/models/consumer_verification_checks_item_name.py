# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ConsumerVerificationChecksItemName = Literal[
    "batch_expiry",
    "commissioning",
    "identity",
    "physical_binding",
    "scan_history",
    "state",
]

CONSUMER_VERIFICATION_CHECKS_ITEM_NAME_VALUES: set[
    ConsumerVerificationChecksItemName
] = {
    "batch_expiry",
    "commissioning",
    "identity",
    "physical_binding",
    "scan_history",
    "state",
}


def check_consumer_verification_checks_item_name(
    value: str,
) -> ConsumerVerificationChecksItemName:
    if value in CONSUMER_VERIFICATION_CHECKS_ITEM_NAME_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ConsumerVerificationChecksItemName, value)
