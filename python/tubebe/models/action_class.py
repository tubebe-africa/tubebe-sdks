# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ActionClass = Literal["a0", "a1", "a2", "a3", "a4"]

ACTION_CLASS_VALUES: set[ActionClass] = {
    "a0",
    "a1",
    "a2",
    "a3",
    "a4",
}


def check_action_class(value: str) -> ActionClass:
    if value in ACTION_CLASS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ActionClass, value)
