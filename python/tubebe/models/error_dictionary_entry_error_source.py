# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ErrorDictionaryEntryErrorSource = Literal["connection", "source_system", "tubebe"]

ERROR_DICTIONARY_ENTRY_ERROR_SOURCE_VALUES: set[ErrorDictionaryEntryErrorSource] = {
    "connection",
    "source_system",
    "tubebe",
}


def check_error_dictionary_entry_error_source(
    value: str,
) -> ErrorDictionaryEntryErrorSource:
    if value in ERROR_DICTIONARY_ENTRY_ERROR_SOURCE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ErrorDictionaryEntryErrorSource, value)
