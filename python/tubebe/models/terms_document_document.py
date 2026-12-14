# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

TermsDocumentDocument = Literal[
    "acceptable_use", "privacy_notice", "regulator_user_terms", "user_terms"
]

TERMS_DOCUMENT_DOCUMENT_VALUES: set[TermsDocumentDocument] = {
    "acceptable_use",
    "privacy_notice",
    "regulator_user_terms",
    "user_terms",
}


def check_terms_document_document(value: str) -> TermsDocumentDocument:
    if value in TERMS_DOCUMENT_DOCUMENT_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(TermsDocumentDocument, value)
