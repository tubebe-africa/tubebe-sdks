# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.invoice_allowances_charges_item_kind import (
    InvoiceAllowancesChargesItemKind,
    check_invoice_allowances_charges_item_kind,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.money import Money


T = TypeVar("T", bound="InvoiceAllowancesChargesItem")


@_attrs_define
class InvoiceAllowancesChargesItem:
    kind: InvoiceAllowancesChargesItemKind | Unset = UNSET
    amount: Money | Unset = UNSET
    """ A monetary amount. `amount` is a decimal string, never a float. """
    tax_code: str | Unset = UNSET
    reason: str | Unset = UNSET
    net_amount: Money | Unset = UNSET
    """ A monetary amount. `amount` is a decimal string, never a float. """
    tax_amount: Money | Unset = UNSET
    """ A monetary amount. `amount` is a decimal string, never a float. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        kind: str | Unset = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind

        amount: dict[str, Any] | Unset = UNSET
        if not isinstance(self.amount, Unset):
            amount = self.amount.to_dict()

        tax_code = self.tax_code

        reason = self.reason

        net_amount: dict[str, Any] | Unset = UNSET
        if not isinstance(self.net_amount, Unset):
            net_amount = self.net_amount.to_dict()

        tax_amount: dict[str, Any] | Unset = UNSET
        if not isinstance(self.tax_amount, Unset):
            tax_amount = self.tax_amount.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if kind is not UNSET:
            field_dict["kind"] = kind
        if amount is not UNSET:
            field_dict["amount"] = amount
        if tax_code is not UNSET:
            field_dict["tax_code"] = tax_code
        if reason is not UNSET:
            field_dict["reason"] = reason
        if net_amount is not UNSET:
            field_dict["net_amount"] = net_amount
        if tax_amount is not UNSET:
            field_dict["tax_amount"] = tax_amount

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.money import Money

        d = dict(src_dict)
        _kind = d.pop("kind", UNSET)
        kind: InvoiceAllowancesChargesItemKind | Unset
        if isinstance(_kind, Unset):
            kind = UNSET
        else:
            kind = check_invoice_allowances_charges_item_kind(_kind)

        _amount = d.pop("amount", UNSET)
        amount: Money | Unset
        if isinstance(_amount, Unset):
            amount = UNSET
        else:
            amount = Money.from_dict(_amount)

        tax_code = d.pop("tax_code", UNSET)

        reason = d.pop("reason", UNSET)

        _net_amount = d.pop("net_amount", UNSET)
        net_amount: Money | Unset
        if isinstance(_net_amount, Unset):
            net_amount = UNSET
        else:
            net_amount = Money.from_dict(_net_amount)

        _tax_amount = d.pop("tax_amount", UNSET)
        tax_amount: Money | Unset
        if isinstance(_tax_amount, Unset):
            tax_amount = UNSET
        else:
            tax_amount = Money.from_dict(_tax_amount)

        invoice_allowances_charges_item = cls(
            kind=kind,
            amount=amount,
            tax_code=tax_code,
            reason=reason,
            net_amount=net_amount,
            tax_amount=tax_amount,
        )

        invoice_allowances_charges_item.additional_properties = d
        return invoice_allowances_charges_item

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
