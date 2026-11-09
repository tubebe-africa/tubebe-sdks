# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

IntegrationMessageDocumentTypeType3Type1 = Literal[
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

INTEGRATION_MESSAGE_DOCUMENT_TYPE_TYPE_3_TYPE_1_VALUES: set[
    IntegrationMessageDocumentTypeType3Type1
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


def check_integration_message_document_type_type_3_type_1(
    value: str,
) -> IntegrationMessageDocumentTypeType3Type1:
    if value in INTEGRATION_MESSAGE_DOCUMENT_TYPE_TYPE_3_TYPE_1_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(IntegrationMessageDocumentTypeType3Type1, value)
