# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

TermsAcceptanceMethod = Literal["api", "checkbox+button"]

TERMS_ACCEPTANCE_METHOD_VALUES: set[TermsAcceptanceMethod] = {
    "api",
    "checkbox+button",
}


def check_terms_acceptance_method(value: str) -> TermsAcceptanceMethod:
    if value in TERMS_ACCEPTANCE_METHOD_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(TermsAcceptanceMethod, value)
