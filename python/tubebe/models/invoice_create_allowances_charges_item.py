# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.invoice_create_allowances_charges_item_kind import (
    InvoiceCreateAllowancesChargesItemKind,
    check_invoice_create_allowances_charges_item_kind,
)

if TYPE_CHECKING:
    from ..models.money import Money


T = TypeVar("T", bound="InvoiceCreateAllowancesChargesItem")


@_attrs_define
class InvoiceCreateAllowancesChargesItem:
    kind: InvoiceCreateAllowancesChargesItemKind
    amount: Money
    """ A monetary amount. `amount` is a decimal string, never a float. """
    tax_code: str
    reason: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        kind: str = self.kind

        amount = self.amount.to_dict()

        tax_code = self.tax_code

        reason = self.reason

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "kind": kind,
                "amount": amount,
                "tax_code": tax_code,
                "reason": reason,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.money import Money

        d = dict(src_dict)
        kind = check_invoice_create_allowances_charges_item_kind(d.pop("kind"))

        amount = Money.from_dict(d.pop("amount"))

        tax_code = d.pop("tax_code")

        reason = d.pop("reason")

        invoice_create_allowances_charges_item = cls(
            kind=kind,
            amount=amount,
            tax_code=tax_code,
            reason=reason,
        )

        invoice_create_allowances_charges_item.additional_properties = d
        return invoice_create_allowances_charges_item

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
