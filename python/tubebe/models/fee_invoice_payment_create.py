# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.fee_invoice_payment_create_channel import (
    FeeInvoicePaymentCreateChannel,
    check_fee_invoice_payment_create_channel,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="FeeInvoicePaymentCreate")


@_attrs_define
class FeeInvoicePaymentCreate:
    channel: FeeInvoicePaymentCreateChannel
    """ mpesa_stk: an M-Pesa prompt on Tubebe's revenue Paybill (whole shillings only); card_checkout: a Paystack
    hosted checkout (card data never touches Tubebe). """
    payer_phone: str | Unset = UNSET
    """ mpesa_stk only: the M-Pesa number to prompt. Personal data: sealed with the payment, never logged or put in
    an event. """
    payer_email: str | Unset = UNSET
    """ card_checkout only. Personal data, as payer_phone. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        channel: str = self.channel

        payer_phone = self.payer_phone

        payer_email = self.payer_email

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "channel": channel,
            }
        )
        if payer_phone is not UNSET:
            field_dict["payer_phone"] = payer_phone
        if payer_email is not UNSET:
            field_dict["payer_email"] = payer_email

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        channel = check_fee_invoice_payment_create_channel(d.pop("channel"))

        payer_phone = d.pop("payer_phone", UNSET)

        payer_email = d.pop("payer_email", UNSET)

        fee_invoice_payment_create = cls(
            channel=channel,
            payer_phone=payer_phone,
            payer_email=payer_email,
        )

        fee_invoice_payment_create.additional_properties = d
        return fee_invoice_payment_create

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
