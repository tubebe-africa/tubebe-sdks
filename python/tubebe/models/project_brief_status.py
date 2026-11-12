# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ProjectBriefStatus = Literal["accepted", "declined", "draft", "sent", "withdrawn"]

PROJECT_BRIEF_STATUS_VALUES: set[ProjectBriefStatus] = {
    "accepted",
    "declined",
    "draft",
    "sent",
    "withdrawn",
}


def check_project_brief_status(value: str) -> ProjectBriefStatus:
    if value in PROJECT_BRIEF_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ProjectBriefStatus, value)
