# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

PartnerPaymentsCapabilitiesPaymentMethodsItem = Literal[
    "bank_transfer", "card", "mobile_money", "other", "pay_later", "rtgs_eft", "wallet"
]

PARTNER_PAYMENTS_CAPABILITIES_PAYMENT_METHODS_ITEM_VALUES: set[
    PartnerPaymentsCapabilitiesPaymentMethodsItem
] = {
    "bank_transfer",
    "card",
    "mobile_money",
    "other",
    "pay_later",
    "rtgs_eft",
    "wallet",
}


def check_partner_payments_capabilities_payment_methods_item(
    value: str,
) -> PartnerPaymentsCapabilitiesPaymentMethodsItem:
    if value in PARTNER_PAYMENTS_CAPABILITIES_PAYMENT_METHODS_ITEM_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(PartnerPaymentsCapabilitiesPaymentMethodsItem, value)
