# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

NetworkRequestStatusNextStep = Literal[
    "none", "onboarding", "reply", "review", "sign_in"
]

NETWORK_REQUEST_STATUS_NEXT_STEP_VALUES: set[NetworkRequestStatusNextStep] = {
    "none",
    "onboarding",
    "reply",
    "review",
    "sign_in",
}


def check_network_request_status_next_step(value: str) -> NetworkRequestStatusNextStep:
    if value in NETWORK_REQUEST_STATUS_NEXT_STEP_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(NetworkRequestStatusNextStep, value)
