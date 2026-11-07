# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

OrganizationEndpointsItemScheme = Literal["0088", "tubebe_id", "tubebe_trade_address"]

ORGANIZATION_ENDPOINTS_ITEM_SCHEME_VALUES: set[OrganizationEndpointsItemScheme] = {
    "0088",
    "tubebe_id",
    "tubebe_trade_address",
}


def check_organization_endpoints_item_scheme(
    value: str,
) -> OrganizationEndpointsItemScheme:
    if value in ORGANIZATION_ENDPOINTS_ITEM_SCHEME_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(OrganizationEndpointsItemScheme, value)
