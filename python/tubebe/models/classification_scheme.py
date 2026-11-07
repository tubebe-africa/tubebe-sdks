# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ClassificationScheme = Literal["etims_item_class", "unspsc"]

CLASSIFICATION_SCHEME_VALUES: set[ClassificationScheme] = {
    "etims_item_class",
    "unspsc",
}


def check_classification_scheme(value: str) -> ClassificationScheme:
    if value in CLASSIFICATION_SCHEME_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ClassificationScheme, value)
