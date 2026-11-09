# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ConnectionPartnerProfileContentFormatsDateFormat = Literal[
    "DD/MM/YYYY", "YYYY-MM-DD", "YYYYMMDD"
]

CONNECTION_PARTNER_PROFILE_CONTENT_FORMATS_DATE_FORMAT_VALUES: set[
    ConnectionPartnerProfileContentFormatsDateFormat
] = {
    "DD/MM/YYYY",
    "YYYY-MM-DD",
    "YYYYMMDD",
}


def check_connection_partner_profile_content_formats_date_format(
    value: str,
) -> ConnectionPartnerProfileContentFormatsDateFormat:
    if value in CONNECTION_PARTNER_PROFILE_CONTENT_FORMATS_DATE_FORMAT_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ConnectionPartnerProfileContentFormatsDateFormat, value)
