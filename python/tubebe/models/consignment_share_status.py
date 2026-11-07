# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ConsignmentShareStatus = Literal["active", "expired", "revoked"]

CONSIGNMENT_SHARE_STATUS_VALUES: set[ConsignmentShareStatus] = {
    "active",
    "expired",
    "revoked",
}


def check_consignment_share_status(value: str) -> ConsignmentShareStatus:
    if value in CONSIGNMENT_SHARE_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ConsignmentShareStatus, value)
