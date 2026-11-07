# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

SharedConsignmentColdChainStatus = Literal["breach", "excursion", "in_range", "no_data"]

SHARED_CONSIGNMENT_COLD_CHAIN_STATUS_VALUES: set[SharedConsignmentColdChainStatus] = {
    "breach",
    "excursion",
    "in_range",
    "no_data",
}


def check_shared_consignment_cold_chain_status(
    value: str,
) -> SharedConsignmentColdChainStatus:
    if value in SHARED_CONSIGNMENT_COLD_CHAIN_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(SharedConsignmentColdChainStatus, value)
