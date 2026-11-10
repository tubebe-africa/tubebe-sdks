# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

TermsAcceptanceInputLocale = Literal["en", "sw"]

TERMS_ACCEPTANCE_INPUT_LOCALE_VALUES: set[TermsAcceptanceInputLocale] = {
    "en",
    "sw",
}


def check_terms_acceptance_input_locale(value: str) -> TermsAcceptanceInputLocale:
    if value in TERMS_ACCEPTANCE_INPUT_LOCALE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(TermsAcceptanceInputLocale, value)
