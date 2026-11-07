# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import (
    TYPE_CHECKING,
    Any,
    Literal,
    TypeVar,
    cast,
)

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.payment_instruction_channel import (
    PaymentInstructionChannel,
    check_payment_instruction_channel,
)
from ..models.payment_instruction_status import (
    PaymentInstructionStatus,
    check_payment_instruction_status,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.bank_instruction import BankInstruction
    from ..models.label import Label


T = TypeVar("T", bound="PaymentInstruction")


@_attrs_define
class PaymentInstruction:
    id: str
    object_: Literal["payment_instruction"]
    payment_id: str
    channel: PaymentInstructionChannel
    status: PaymentInstructionStatus
    """ queued - an M-Pesa prompt or card checkout accepted for sending, nothing sent yet (follow
    payment.initiation); outcome_unknown - the provider outcome is not known yet; the payment can be neither
    cancelled nor expired meanwhile (ADR-RAIL-01 section 3a). """
    attempt_no: int
    """ Provider attempt number on the payment (DS-174 E-1: 2 or more for a new attempt after a provider-confirmed
    final one); the provider reference is recorded before each call. """
    payee_display_name: str
    """ The name the payer should see on the M-Pesa prompt or bank screen. """
    display_text: Label
    """ User-facing text in English and Kiswahili (advised register """
    created_at: datetime.datetime
    provider_reference: None | str | Unset = UNSET
    """ CheckoutRequestID, OriginatorConversationID, Jenga or Paystack reference of the current attempt. """
    business_short_code: None | str | Unset = UNSET
    """ Paybill or Till to pay (Tubebe's collection Paybill, or the supplier's for merchant-direct). """
    account_reference: None | str | Unset = UNSET
    """ Account number to enter (the collection reference, or the supplier's account reference). """
    bank: BankInstruction | None | Unset = UNSET
    checkout_url: None | str | Unset = UNSET
    """ Paystack hosted checkout (card data never touches Tubebe). Null on the 202 of an asynchronous checkout: read
    payment.initiation.checkout_url once it is sent. """
    payer_phone_last3: None | str | Unset = UNSET
    expires_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.bank_instruction import BankInstruction

        id = self.id

        object_ = self.object_

        payment_id = self.payment_id

        channel: str = self.channel

        status: str = self.status

        attempt_no = self.attempt_no

        payee_display_name = self.payee_display_name

        display_text = self.display_text.to_dict()

        created_at = self.created_at.isoformat()

        provider_reference: None | str | Unset
        if isinstance(self.provider_reference, Unset):
            provider_reference = UNSET
        else:
            provider_reference = self.provider_reference

        business_short_code: None | str | Unset
        if isinstance(self.business_short_code, Unset):
            business_short_code = UNSET
        else:
            business_short_code = self.business_short_code

        account_reference: None | str | Unset
        if isinstance(self.account_reference, Unset):
            account_reference = UNSET
        else:
            account_reference = self.account_reference

        bank: dict[str, Any] | None | Unset
        if isinstance(self.bank, Unset):
            bank = UNSET
        elif isinstance(self.bank, BankInstruction):
            bank = self.bank.to_dict()
        else:
            bank = self.bank

        checkout_url: None | str | Unset
        if isinstance(self.checkout_url, Unset):
            checkout_url = UNSET
        else:
            checkout_url = self.checkout_url

        payer_phone_last3: None | str | Unset
        if isinstance(self.payer_phone_last3, Unset):
            payer_phone_last3 = UNSET
        else:
            payer_phone_last3 = self.payer_phone_last3

        expires_at: None | str | Unset
        if isinstance(self.expires_at, Unset):
            expires_at = UNSET
        elif isinstance(self.expires_at, datetime.datetime):
            expires_at = self.expires_at.isoformat()
        else:
            expires_at = self.expires_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "object": object_,
                "payment_id": payment_id,
                "channel": channel,
                "status": status,
                "attempt_no": attempt_no,
                "payee_display_name": payee_display_name,
                "display_text": display_text,
                "created_at": created_at,
            }
        )
        if provider_reference is not UNSET:
            field_dict["provider_reference"] = provider_reference
        if business_short_code is not UNSET:
            field_dict["business_short_code"] = business_short_code
        if account_reference is not UNSET:
            field_dict["account_reference"] = account_reference
        if bank is not UNSET:
            field_dict["bank"] = bank
        if checkout_url is not UNSET:
            field_dict["checkout_url"] = checkout_url
        if payer_phone_last3 is not UNSET:
            field_dict["payer_phone_last3"] = payer_phone_last3
        if expires_at is not UNSET:
            field_dict["expires_at"] = expires_at

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.bank_instruction import BankInstruction
        from ..models.label import Label

        d = dict(src_dict)
        id = d.pop("id")

        object_ = cast(Literal["payment_instruction"], d.pop("object"))
        if object_ != "payment_instruction":
            raise ValueError(
                f"object must match const 'payment_instruction', got '{object_}'"
            )

        payment_id = d.pop("payment_id")

        channel = check_payment_instruction_channel(d.pop("channel"))

        status = check_payment_instruction_status(d.pop("status"))

        attempt_no = d.pop("attempt_no")

        payee_display_name = d.pop("payee_display_name")

        display_text = Label.from_dict(d.pop("display_text"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        def _parse_provider_reference(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        provider_reference = _parse_provider_reference(
            d.pop("provider_reference", UNSET)
        )

        def _parse_business_short_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        business_short_code = _parse_business_short_code(
            d.pop("business_short_code", UNSET)
        )

        def _parse_account_reference(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        account_reference = _parse_account_reference(d.pop("account_reference", UNSET))

        def _parse_bank(data: object) -> BankInstruction | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                bank_type_0 = BankInstruction.from_dict(data)

                return bank_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(BankInstruction | None | Unset, data)

        bank = _parse_bank(d.pop("bank", UNSET))

        def _parse_checkout_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        checkout_url = _parse_checkout_url(d.pop("checkout_url", UNSET))

        def _parse_payer_phone_last3(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        payer_phone_last3 = _parse_payer_phone_last3(d.pop("payer_phone_last3", UNSET))

        def _parse_expires_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                expires_at_type_0 = datetime.datetime.fromisoformat(data)

                return expires_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        expires_at = _parse_expires_at(d.pop("expires_at", UNSET))

        payment_instruction = cls(
            id=id,
            object_=object_,
            payment_id=payment_id,
            channel=channel,
            status=status,
            attempt_no=attempt_no,
            payee_display_name=payee_display_name,
            display_text=display_text,
            created_at=created_at,
            provider_reference=provider_reference,
            business_short_code=business_short_code,
            account_reference=account_reference,
            bank=bank,
            checkout_url=checkout_url,
            payer_phone_last3=payer_phone_last3,
            expires_at=expires_at,
        )

        payment_instruction.additional_properties = d
        return payment_instruction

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
