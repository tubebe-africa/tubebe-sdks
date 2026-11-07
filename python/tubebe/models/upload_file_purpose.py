# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

UploadFilePurpose = Literal[
    "compliance_evidence", "delivery_photo", "delivery_signature"
]

UPLOAD_FILE_PURPOSE_VALUES: set[UploadFilePurpose] = {
    "compliance_evidence",
    "delivery_photo",
    "delivery_signature",
}


def check_upload_file_purpose(value: str) -> UploadFilePurpose:
    if value in UPLOAD_FILE_PURPOSE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(UploadFilePurpose, value)
