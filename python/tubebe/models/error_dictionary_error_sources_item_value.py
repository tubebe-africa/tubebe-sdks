# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ErrorDictionaryErrorSourcesItemValue = Literal["connection", "source_system", "tubebe"]

ERROR_DICTIONARY_ERROR_SOURCES_ITEM_VALUE_VALUES: set[
    ErrorDictionaryErrorSourcesItemValue
] = {
    "connection",
    "source_system",
    "tubebe",
}


def check_error_dictionary_error_sources_item_value(
    value: str,
) -> ErrorDictionaryErrorSourcesItemValue:
    if value in ERROR_DICTIONARY_ERROR_SOURCES_ITEM_VALUE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ErrorDictionaryErrorSourcesItemValue, value)
