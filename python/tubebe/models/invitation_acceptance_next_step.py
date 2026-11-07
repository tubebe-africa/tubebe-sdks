# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

InvitationAcceptanceNextStep = Literal["check_email", "sign_in"]

INVITATION_ACCEPTANCE_NEXT_STEP_VALUES: set[InvitationAcceptanceNextStep] = {
    "check_email",
    "sign_in",
}


def check_invitation_acceptance_next_step(value: str) -> InvitationAcceptanceNextStep:
    if value in INVITATION_ACCEPTANCE_NEXT_STEP_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(InvitationAcceptanceNextStep, value)
