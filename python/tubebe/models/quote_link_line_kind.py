# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

QuoteLinkLineKind = Literal[
    "addon",
    "commitment_topup",
    "included",
    "not_available",
    "plan_fee",
    "revenue_share",
    "usage",
]

QUOTE_LINK_LINE_KIND_VALUES: set[QuoteLinkLineKind] = {
    "addon",
    "commitment_topup",
    "included",
    "not_available",
    "plan_fee",
    "revenue_share",
    "usage",
}


def check_quote_link_line_kind(value: str) -> QuoteLinkLineKind:
    if value in QUOTE_LINK_LINE_KIND_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(QuoteLinkLineKind, value)
