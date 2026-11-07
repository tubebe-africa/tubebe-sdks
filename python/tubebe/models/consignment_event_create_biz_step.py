# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ConsignmentEventCreateBizStep = Literal[
    "accepting",
    "arriving",
    "departing",
    "holding",
    "inspecting",
    "loading",
    "other",
    "receiving",
    "sampling",
    "shipping",
    "staging_outbound",
    "stocking",
    "storing",
    "transporting",
    "unloading",
]

CONSIGNMENT_EVENT_CREATE_BIZ_STEP_VALUES: set[ConsignmentEventCreateBizStep] = {
    "accepting",
    "arriving",
    "departing",
    "holding",
    "inspecting",
    "loading",
    "other",
    "receiving",
    "sampling",
    "shipping",
    "staging_outbound",
    "stocking",
    "storing",
    "transporting",
    "unloading",
}


def check_consignment_event_create_biz_step(
    value: str,
) -> ConsignmentEventCreateBizStep:
    if value in CONSIGNMENT_EVENT_CREATE_BIZ_STEP_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ConsignmentEventCreateBizStep, value)
