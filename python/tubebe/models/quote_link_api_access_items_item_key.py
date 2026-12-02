# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

QuoteLinkAPIAccessItemsItemKey = Literal[
    "included", "not_available", "production_keys", "rate_limit", "sandbox", "sdks"
]

QUOTE_LINK_API_ACCESS_ITEMS_ITEM_KEY_VALUES: set[QuoteLinkAPIAccessItemsItemKey] = {
    "included",
    "not_available",
    "production_keys",
    "rate_limit",
    "sandbox",
    "sdks",
}


def check_quote_link_api_access_items_item_key(
    value: str,
) -> QuoteLinkAPIAccessItemsItemKey:
    if value in QUOTE_LINK_API_ACCESS_ITEMS_ITEM_KEY_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(QuoteLinkAPIAccessItemsItemKey, value)
