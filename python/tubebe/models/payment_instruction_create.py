# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.payment_instruction_create_channel import (
    PaymentInstructionCreateChannel,
    check_payment_instruction_create_channel,
)
from ..models.payment_instruction_create_language import (
    PaymentInstructionCreateLanguage,
    check_payment_instruction_create_language,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="PaymentInstructionCreate")


@_attrs_define
class PaymentInstructionCreate:
    channel: PaymentInstructionCreateChannel
    """ mpesa_stk and card_checkout are asynchronous (DS-173): by the payer, for a controlled-collection payment,
    answered 202 with the queued instruction (payment_initiation_enabled; sandbox only). cash_on_delivery is for
    cash-on-delivery payments only. """
    payer_phone: str | Unset = UNSET
    """ mpesa_stk only (required there; refused for any other channel): the payer's M-Pesa phone that receives the
    prompt. Purpose: the prompt needs it. Sealed at rest, never logged, never in an event, a URL or an approval; the
    last 3 digits are shown; deleted 30 days after the payment resolves (provisional, ADR-RAIL-09). """
    payer_email: str | Unset = UNSET
    """ card_checkout only (required there; refused for any other channel): the card payer's e-mail, which Paystack
    requires. Purpose: the checkout needs it. Sealed at rest, never logged, never in an event, a URL or an approval;
    deleted 30 days after the payment resolves (provisional, ADR-RAIL-09). """
    language: PaymentInstructionCreateLanguage | Unset = "en"
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        channel: str = self.channel

        payer_phone = self.payer_phone

        payer_email = self.payer_email

        language: str | Unset = UNSET
        if not isinstance(self.language, Unset):
            language = self.language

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
        if language is not UNSET:
            field_dict["language"] = language

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        channel = check_payment_instruction_create_channel(d.pop("channel"))

        payer_phone = d.pop("payer_phone", UNSET)

        payer_email = d.pop("payer_email", UNSET)

        _language = d.pop("language", UNSET)
        language: PaymentInstructionCreateLanguage | Unset
        if isinstance(_language, Unset):
            language = UNSET
        else:
            language = check_payment_instruction_create_language(_language)

        payment_instruction_create = cls(
            channel=channel,
            payer_phone=payer_phone,
            payer_email=payer_email,
            language=language,
        )

        payment_instruction_create.additional_properties = d
        return payment_instruction_create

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
