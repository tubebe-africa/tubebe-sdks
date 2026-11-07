# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

StoredFilePurpose = Literal[
    "compliance_evidence", "delivery_photo", "delivery_signature"
]

STORED_FILE_PURPOSE_VALUES: set[StoredFilePurpose] = {
    "compliance_evidence",
    "delivery_photo",
    "delivery_signature",
}


def check_stored_file_purpose(value: str) -> StoredFilePurpose:
    if value in STORED_FILE_PURPOSE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(StoredFilePurpose, value)
