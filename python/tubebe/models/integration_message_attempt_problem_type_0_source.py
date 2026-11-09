# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

IntegrationMessageAttemptProblemType0Source = Literal[
    "connection", "source_system", "tubebe"
]

INTEGRATION_MESSAGE_ATTEMPT_PROBLEM_TYPE_0_SOURCE_VALUES: set[
    IntegrationMessageAttemptProblemType0Source
] = {
    "connection",
    "source_system",
    "tubebe",
}


def check_integration_message_attempt_problem_type_0_source(
    value: str,
) -> IntegrationMessageAttemptProblemType0Source:
    if value in INTEGRATION_MESSAGE_ATTEMPT_PROBLEM_TYPE_0_SOURCE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(IntegrationMessageAttemptProblemType0Source, value)
