# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

IntegrationExceptionResolveOutcome = Literal["ignored", "resolved"]

INTEGRATION_EXCEPTION_RESOLVE_OUTCOME_VALUES: set[
    IntegrationExceptionResolveOutcome
] = {
    "ignored",
    "resolved",
}


def check_integration_exception_resolve_outcome(
    value: str,
) -> IntegrationExceptionResolveOutcome:
    if value in INTEGRATION_EXCEPTION_RESOLVE_OUTCOME_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(IntegrationExceptionResolveOutcome, value)
