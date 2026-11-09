# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

IntegrationMessageAttemptCreateOutcome = Literal["failed", "retrying", "succeeded"]

INTEGRATION_MESSAGE_ATTEMPT_CREATE_OUTCOME_VALUES: set[
    IntegrationMessageAttemptCreateOutcome
] = {
    "failed",
    "retrying",
    "succeeded",
}


def check_integration_message_attempt_create_outcome(
    value: str,
) -> IntegrationMessageAttemptCreateOutcome:
    if value in INTEGRATION_MESSAGE_ATTEMPT_CREATE_OUTCOME_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(IntegrationMessageAttemptCreateOutcome, value)
