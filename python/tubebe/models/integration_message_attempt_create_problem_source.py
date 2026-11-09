# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

IntegrationMessageAttemptCreateProblemSource = Literal[
    "connection", "source_system", "tubebe"
]

INTEGRATION_MESSAGE_ATTEMPT_CREATE_PROBLEM_SOURCE_VALUES: set[
    IntegrationMessageAttemptCreateProblemSource
] = {
    "connection",
    "source_system",
    "tubebe",
}


def check_integration_message_attempt_create_problem_source(
    value: str,
) -> IntegrationMessageAttemptCreateProblemSource:
    if value in INTEGRATION_MESSAGE_ATTEMPT_CREATE_PROBLEM_SOURCE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(IntegrationMessageAttemptCreateProblemSource, value)
