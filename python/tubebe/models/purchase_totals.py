# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

T = TypeVar("T", bound="PurchaseTotals")


@_attrs_define
class PurchaseTotals:
    taxable_amount: str
    """ Exact decimal (KES). """
    tax_amount: str
    total_amount: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        taxable_amount = self.taxable_amount

        tax_amount = self.tax_amount

        total_amount = self.total_amount

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "taxable_amount": taxable_amount,
                "tax_amount": tax_amount,
                "total_amount": total_amount,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        taxable_amount = d.pop("taxable_amount")

        tax_amount = d.pop("tax_amount")

        total_amount = d.pop("total_amount")

        purchase_totals = cls(
            taxable_amount=taxable_amount,
            tax_amount=tax_amount,
            total_amount=total_amount,
        )

        purchase_totals.additional_properties = d
        return purchase_totals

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
