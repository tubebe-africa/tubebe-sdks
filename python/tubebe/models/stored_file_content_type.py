# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

StoredFileContentType = Literal["image/jpeg", "image/png"]

STORED_FILE_CONTENT_TYPE_VALUES: set[StoredFileContentType] = {
    "image/jpeg",
    "image/png",
}


def check_stored_file_content_type(value: str) -> StoredFileContentType:
    if value in STORED_FILE_CONTENT_TYPE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(StoredFileContentType, value)
