# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

TermsAcceptanceInputDocument = Literal[
    "acceptable_use", "privacy_notice", "regulator_user_terms", "user_terms"
]

TERMS_ACCEPTANCE_INPUT_DOCUMENT_VALUES: set[TermsAcceptanceInputDocument] = {
    "acceptable_use",
    "privacy_notice",
    "regulator_user_terms",
    "user_terms",
}


def check_terms_acceptance_input_document(value: str) -> TermsAcceptanceInputDocument:
    if value in TERMS_ACCEPTANCE_INPUT_DOCUMENT_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(TermsAcceptanceInputDocument, value)
