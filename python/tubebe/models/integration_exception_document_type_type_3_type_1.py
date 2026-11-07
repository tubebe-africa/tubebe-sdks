# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

IntegrationExceptionDocumentTypeType3Type1 = Literal[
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

INTEGRATION_EXCEPTION_DOCUMENT_TYPE_TYPE_3_TYPE_1_VALUES: set[
    IntegrationExceptionDocumentTypeType3Type1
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


def check_integration_exception_document_type_type_3_type_1(
    value: str,
) -> IntegrationExceptionDocumentTypeType3Type1:
    if value in INTEGRATION_EXCEPTION_DOCUMENT_TYPE_TYPE_3_TYPE_1_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(IntegrationExceptionDocumentTypeType3Type1, value)
