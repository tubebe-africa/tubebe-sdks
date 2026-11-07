# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ProductBatchResultResultsItemStatus = Literal[
    "created", "rejected", "unchanged", "updated"
]

PRODUCT_BATCH_RESULT_RESULTS_ITEM_STATUS_VALUES: set[
    ProductBatchResultResultsItemStatus
] = {
    "created",
    "rejected",
    "unchanged",
    "updated",
}


def check_product_batch_result_results_item_status(
    value: str,
) -> ProductBatchResultResultsItemStatus:
    if value in PRODUCT_BATCH_RESULT_RESULTS_ITEM_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ProductBatchResultResultsItemStatus, value)
