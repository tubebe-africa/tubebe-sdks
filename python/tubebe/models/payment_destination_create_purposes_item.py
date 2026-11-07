# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

PaymentDestinationCreatePurposesItem = Literal["receive_payments", "receive_payouts"]

PAYMENT_DESTINATION_CREATE_PURPOSES_ITEM_VALUES: set[
    PaymentDestinationCreatePurposesItem
] = {
    "receive_payments",
    "receive_payouts",
}


def check_payment_destination_create_purposes_item(
    value: str,
) -> PaymentDestinationCreatePurposesItem:
    if value in PAYMENT_DESTINATION_CREATE_PURPOSES_ITEM_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(PaymentDestinationCreatePurposesItem, value)
