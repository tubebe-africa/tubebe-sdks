# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.payment_evidence_create_kind import (
    PaymentEvidenceCreateKind,
    check_payment_evidence_create_kind,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.money import Money


T = TypeVar("T", bound="PaymentEvidenceCreate")


@_attrs_define
class PaymentEvidenceCreate:
    kind: PaymentEvidenceCreateKind
    amount: Money
    """ A monetary amount. `amount` is a decimal string, never a float. """
    occurred_at: datetime.datetime
    provider_reference: str | Unset = UNSET
    """ The M-Pesa confirmation code or bank reference the payer saw; used for matching only, never as proof. """
    file_id: str | Unset = UNSET
    """ document_supported: a receipt image (may show a phone number). Stored as a reference, never trusted. """
    note: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        kind: str = self.kind

        amount = self.amount.to_dict()

        occurred_at = self.occurred_at.isoformat()

        provider_reference = self.provider_reference

        file_id = self.file_id

        note = self.note

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "kind": kind,
                "amount": amount,
                "occurred_at": occurred_at,
            }
        )
        if provider_reference is not UNSET:
            field_dict["provider_reference"] = provider_reference
        if file_id is not UNSET:
            field_dict["file_id"] = file_id
        if note is not UNSET:
            field_dict["note"] = note

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.money import Money

        d = dict(src_dict)
        kind = check_payment_evidence_create_kind(d.pop("kind"))

        amount = Money.from_dict(d.pop("amount"))

        occurred_at = datetime.datetime.fromisoformat(d.pop("occurred_at"))

        provider_reference = d.pop("provider_reference", UNSET)

        file_id = d.pop("file_id", UNSET)

        note = d.pop("note", UNSET)

        payment_evidence_create = cls(
            kind=kind,
            amount=amount,
            occurred_at=occurred_at,
            provider_reference=provider_reference,
            file_id=file_id,
            note=note,
        )

        payment_evidence_create.additional_properties = d
        return payment_evidence_create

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
