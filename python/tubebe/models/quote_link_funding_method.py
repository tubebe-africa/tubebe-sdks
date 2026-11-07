# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

QuoteLinkFundingMethod = Literal["postpaid_invoice", "prepaid_credits"]

QUOTE_LINK_FUNDING_METHOD_VALUES: set[QuoteLinkFundingMethod] = {
    "postpaid_invoice",
    "prepaid_credits",
}


def check_quote_link_funding_method(value: str) -> QuoteLinkFundingMethod:
    if value in QUOTE_LINK_FUNDING_METHOD_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(QuoteLinkFundingMethod, value)
