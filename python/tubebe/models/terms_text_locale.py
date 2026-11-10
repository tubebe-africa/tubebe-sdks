# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

TermsTextLocale = Literal["en", "sw"]

TERMS_TEXT_LOCALE_VALUES: set[TermsTextLocale] = {
    "en",
    "sw",
}


def check_terms_text_locale(value: str) -> TermsTextLocale:
    if value in TERMS_TEXT_LOCALE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(TermsTextLocale, value)
