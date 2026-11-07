# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

SubmissionAttemptKind = Literal["resend_probe", "route_lookup", "submit"]

SUBMISSION_ATTEMPT_KIND_VALUES: set[SubmissionAttemptKind] = {
    "resend_probe",
    "route_lookup",
    "submit",
}


def check_submission_attempt_kind(value: str) -> SubmissionAttemptKind:
    if value in SUBMISSION_ATTEMPT_KIND_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(SubmissionAttemptKind, value)
