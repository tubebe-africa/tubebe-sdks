# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

TermsDocumentKind = Literal["accept", "acknowledge"]

TERMS_DOCUMENT_KIND_VALUES: set[TermsDocumentKind] = {
    "accept",
    "acknowledge",
}


def check_terms_document_kind(value: str) -> TermsDocumentKind:
    if value in TERMS_DOCUMENT_KIND_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(TermsDocumentKind, value)
