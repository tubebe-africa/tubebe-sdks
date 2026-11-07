# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ConsignmentEventCreateCorrectionReason = Literal["did_not_occur", "incorrect_data"]

CONSIGNMENT_EVENT_CREATE_CORRECTION_REASON_VALUES: set[
    ConsignmentEventCreateCorrectionReason
] = {
    "did_not_occur",
    "incorrect_data",
}


def check_consignment_event_create_correction_reason(
    value: str,
) -> ConsignmentEventCreateCorrectionReason:
    if value in CONSIGNMENT_EVENT_CREATE_CORRECTION_REASON_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ConsignmentEventCreateCorrectionReason, value)
