# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ProjectBriefCreateTimeline = Literal[
    "not_fixed", "one_to_three_months", "three_to_six_months", "within_a_month"
]

PROJECT_BRIEF_CREATE_TIMELINE_VALUES: set[ProjectBriefCreateTimeline] = {
    "not_fixed",
    "one_to_three_months",
    "three_to_six_months",
    "within_a_month",
}


def check_project_brief_create_timeline(value: str) -> ProjectBriefCreateTimeline:
    if value in PROJECT_BRIEF_CREATE_TIMELINE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ProjectBriefCreateTimeline, value)
