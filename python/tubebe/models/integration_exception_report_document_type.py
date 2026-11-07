# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

IntegrationExceptionReportDocumentType = Literal[
    "credit_note",
    "delivery",
    "despatch_advice",
    "invoice",
    "offer",
    "order",
    "order_response",
    "other",
    "product",
    "receipt_advice",
    "shipment",
    "stock",
]

INTEGRATION_EXCEPTION_REPORT_DOCUMENT_TYPE_VALUES: set[
    IntegrationExceptionReportDocumentType
] = {
    "credit_note",
    "delivery",
    "despatch_advice",
    "invoice",
    "offer",
    "order",
    "order_response",
    "other",
    "product",
    "receipt_advice",
    "shipment",
    "stock",
}


def check_integration_exception_report_document_type(
    value: str,
) -> IntegrationExceptionReportDocumentType:
    if value in INTEGRATION_EXCEPTION_REPORT_DOCUMENT_TYPE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(IntegrationExceptionReportDocumentType, value)
