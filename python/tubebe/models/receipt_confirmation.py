# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.money import Money


T = TypeVar("T", bound="ReceiptConfirmation")


@_attrs_define
class ReceiptConfirmation:
    amount: Money
    """ A monetary amount. `amount` is a decimal string, never a float. """
    received_at: datetime.datetime
    destination_id: str | Unset = UNSET
    """ Your verified destination the money reached (the payment's pinned one). Required except for cash on
    delivery. """
    provider_reference: str | Unset = UNSET
    note: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        amount = self.amount.to_dict()

        received_at = self.received_at.isoformat()

        destination_id = self.destination_id

        provider_reference = self.provider_reference

        note = self.note

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "amount": amount,
                "received_at": received_at,
            }
        )
        if destination_id is not UNSET:
            field_dict["destination_id"] = destination_id
        if provider_reference is not UNSET:
            field_dict["provider_reference"] = provider_reference
        if note is not UNSET:
            field_dict["note"] = note

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.money import Money

        d = dict(src_dict)
        amount = Money.from_dict(d.pop("amount"))

        received_at = datetime.datetime.fromisoformat(d.pop("received_at"))

        destination_id = d.pop("destination_id", UNSET)

        provider_reference = d.pop("provider_reference", UNSET)

        note = d.pop("note", UNSET)

        receipt_confirmation = cls(
            amount=amount,
            received_at=received_at,
            destination_id=destination_id,
            provider_reference=provider_reference,
            note=note,
        )

        receipt_confirmation.additional_properties = d
        return receipt_confirmation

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
