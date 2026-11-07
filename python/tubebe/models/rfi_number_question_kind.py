# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

RfiNumberQuestionKind = Literal["count", "money"]

RFI_NUMBER_QUESTION_KIND_VALUES: set[RfiNumberQuestionKind] = {
    "count",
    "money",
}


def check_rfi_number_question_kind(value: str) -> RfiNumberQuestionKind:
    if value in RFI_NUMBER_QUESTION_KIND_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(RfiNumberQuestionKind, value)
