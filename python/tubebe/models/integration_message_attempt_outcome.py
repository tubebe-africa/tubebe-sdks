# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

IntegrationMessageAttemptOutcome = Literal["failed", "retrying", "succeeded"]

INTEGRATION_MESSAGE_ATTEMPT_OUTCOME_VALUES: set[IntegrationMessageAttemptOutcome] = {
    "failed",
    "retrying",
    "succeeded",
}


def check_integration_message_attempt_outcome(
    value: str,
) -> IntegrationMessageAttemptOutcome:
    if value in INTEGRATION_MESSAGE_ATTEMPT_OUTCOME_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(IntegrationMessageAttemptOutcome, value)
