# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

RfiCommonQuestionKind = Literal["choice", "reference", "roles", "text"]

RFI_COMMON_QUESTION_KIND_VALUES: set[RfiCommonQuestionKind] = {
    "choice",
    "reference",
    "roles",
    "text",
}


def check_rfi_common_question_kind(value: str) -> RfiCommonQuestionKind:
    if value in RFI_COMMON_QUESTION_KIND_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(RfiCommonQuestionKind, value)
