# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

IntegrationMessageCreateDocumentType = Literal[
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

INTEGRATION_MESSAGE_CREATE_DOCUMENT_TYPE_VALUES: set[
    IntegrationMessageCreateDocumentType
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


def check_integration_message_create_document_type(
    value: str,
) -> IntegrationMessageCreateDocumentType:
    if value in INTEGRATION_MESSAGE_CREATE_DOCUMENT_TYPE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(IntegrationMessageCreateDocumentType, value)
