# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ConsignmentDocumentsItemSource = Literal["afa", "kentrade", "kephis", "manual", "nhts"]

CONSIGNMENT_DOCUMENTS_ITEM_SOURCE_VALUES: set[ConsignmentDocumentsItemSource] = {
    "afa",
    "kentrade",
    "kephis",
    "manual",
    "nhts",
}


def check_consignment_documents_item_source(
    value: str,
) -> ConsignmentDocumentsItemSource:
    if value in CONSIGNMENT_DOCUMENTS_ITEM_SOURCE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ConsignmentDocumentsItemSource, value)
