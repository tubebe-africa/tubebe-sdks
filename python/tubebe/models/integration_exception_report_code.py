# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

IntegrationExceptionReportCode = Literal[
    "connector_auth_expired",
    "connector_unavailable",
    "duplicate_document",
    "order_not_found",
    "other",
    "period_closed",
    "price_change_not_supported",
    "state_conflict",
    "unknown_gtin",
    "unmapped_product",
    "unmapped_unit",
    "unsupported_field",
]

INTEGRATION_EXCEPTION_REPORT_CODE_VALUES: set[IntegrationExceptionReportCode] = {
    "connector_auth_expired",
    "connector_unavailable",
    "duplicate_document",
    "order_not_found",
    "other",
    "period_closed",
    "price_change_not_supported",
    "state_conflict",
    "unknown_gtin",
    "unmapped_product",
    "unmapped_unit",
    "unsupported_field",
}


def check_integration_exception_report_code(
    value: str,
) -> IntegrationExceptionReportCode:
    if value in INTEGRATION_EXCEPTION_REPORT_CODE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(IntegrationExceptionReportCode, value)
