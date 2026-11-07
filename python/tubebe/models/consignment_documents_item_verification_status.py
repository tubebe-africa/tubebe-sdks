# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ConsignmentDocumentsItemVerificationStatus = Literal[
    "rejected", "unverified", "verified"
]

CONSIGNMENT_DOCUMENTS_ITEM_VERIFICATION_STATUS_VALUES: set[
    ConsignmentDocumentsItemVerificationStatus
] = {
    "rejected",
    "unverified",
    "verified",
}


def check_consignment_documents_item_verification_status(
    value: str,
) -> ConsignmentDocumentsItemVerificationStatus:
    if value in CONSIGNMENT_DOCUMENTS_ITEM_VERIFICATION_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ConsignmentDocumentsItemVerificationStatus, value)
