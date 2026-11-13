# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

IntegrationExceptionCode = Literal[
    "connector_auth_expired",
    "connector_unavailable",
    "duplicate_document",
    "order_not_found",
    "other",
    "period_closed",
    "price_change_not_supported",
    "state_conflict",
    "stock_sync_stale",
    "unknown_gtin",
    "unmapped_product",
    "unmapped_unit",
    "unsupported_field",
]

INTEGRATION_EXCEPTION_CODE_VALUES: set[IntegrationExceptionCode] = {
    "connector_auth_expired",
    "connector_unavailable",
    "duplicate_document",
    "order_not_found",
    "other",
    "period_closed",
    "price_change_not_supported",
    "state_conflict",
    "stock_sync_stale",
    "unknown_gtin",
    "unmapped_product",
    "unmapped_unit",
    "unsupported_field",
}


def check_integration_exception_code(value: str) -> IntegrationExceptionCode:
    if value in INTEGRATION_EXCEPTION_CODE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(IntegrationExceptionCode, value)
