# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="DestinationIdentifiers")


@_attrs_define
class DestinationIdentifiers:
    """Per scheme: mpesa_paybill business_short_code (and optionally account_reference); mpesa_till till_number;
    bank_account bank_code and account_number; mpesa_phone mpesa_phone. Nothing else.

    """

    business_short_code: str | Unset = UNSET
    till_number: str | Unset = UNSET
    account_reference: str | Unset = UNSET
    """ Paybill account number the payer enters, if any. """
    bank_code: str | Unset = UNSET
    account_number: str | Unset = UNSET
    mpesa_phone: str | Unset = UNSET
    """ Sole traders paid by B2C. Stored encrypted; never returned (mpesa_phone_last3 is). """
    mpesa_phone_last3: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        business_short_code = self.business_short_code

        till_number = self.till_number

        account_reference = self.account_reference

        bank_code = self.bank_code

        account_number = self.account_number

        mpesa_phone = self.mpesa_phone

        mpesa_phone_last3 = self.mpesa_phone_last3

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if business_short_code is not UNSET:
            field_dict["business_short_code"] = business_short_code
        if till_number is not UNSET:
            field_dict["till_number"] = till_number
        if account_reference is not UNSET:
            field_dict["account_reference"] = account_reference
        if bank_code is not UNSET:
            field_dict["bank_code"] = bank_code
        if account_number is not UNSET:
            field_dict["account_number"] = account_number
        if mpesa_phone is not UNSET:
            field_dict["mpesa_phone"] = mpesa_phone
        if mpesa_phone_last3 is not UNSET:
            field_dict["mpesa_phone_last3"] = mpesa_phone_last3

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        business_short_code = d.pop("business_short_code", UNSET)

        till_number = d.pop("till_number", UNSET)

        account_reference = d.pop("account_reference", UNSET)

        bank_code = d.pop("bank_code", UNSET)

        account_number = d.pop("account_number", UNSET)

        mpesa_phone = d.pop("mpesa_phone", UNSET)

        mpesa_phone_last3 = d.pop("mpesa_phone_last3", UNSET)

        destination_identifiers = cls(
            business_short_code=business_short_code,
            till_number=till_number,
            account_reference=account_reference,
            bank_code=bank_code,
            account_number=account_number,
            mpesa_phone=mpesa_phone,
            mpesa_phone_last3=mpesa_phone_last3,
        )

        destination_identifiers.additional_properties = d
        return destination_identifiers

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
