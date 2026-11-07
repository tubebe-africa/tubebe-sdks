# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

RfiAnswersEtimsRegistered = Literal["no", "not_sure", "yes"]

RFI_ANSWERS_ETIMS_REGISTERED_VALUES: set[RfiAnswersEtimsRegistered] = {
    "no",
    "not_sure",
    "yes",
}


def check_rfi_answers_etims_registered(value: str) -> RfiAnswersEtimsRegistered:
    if value in RFI_ANSWERS_ETIMS_REGISTERED_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(RfiAnswersEtimsRegistered, value)
