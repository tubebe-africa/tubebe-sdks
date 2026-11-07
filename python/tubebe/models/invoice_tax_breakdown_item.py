# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.invoice_tax_breakdown_item_tax_exemption import (
        InvoiceTaxBreakdownItemTaxExemption,
    )
    from ..models.money import Money


T = TypeVar("T", bound="InvoiceTaxBreakdownItem")


@_attrs_define
class InvoiceTaxBreakdownItem:
    tax_code: str
    rate: str
    """ Percent. """
    taxable_amount: Money
    """ A monetary amount. `amount` is a decimal string, never a float. """
    tax_amount: Money
    """ A monetary amount. `amount` is a decimal string, never a float. """
    tax_exemption: InvoiceTaxBreakdownItemTaxExemption | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        tax_code = self.tax_code

        rate = self.rate

        taxable_amount = self.taxable_amount.to_dict()

        tax_amount = self.tax_amount.to_dict()

        tax_exemption: dict[str, Any] | Unset = UNSET
        if not isinstance(self.tax_exemption, Unset):
            tax_exemption = self.tax_exemption.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "tax_code": tax_code,
                "rate": rate,
                "taxable_amount": taxable_amount,
                "tax_amount": tax_amount,
            }
        )
        if tax_exemption is not UNSET:
            field_dict["tax_exemption"] = tax_exemption

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.invoice_tax_breakdown_item_tax_exemption import (
            InvoiceTaxBreakdownItemTaxExemption,
        )
        from ..models.money import Money

        d = dict(src_dict)
        tax_code = d.pop("tax_code")

        rate = d.pop("rate")

        taxable_amount = Money.from_dict(d.pop("taxable_amount"))

        tax_amount = Money.from_dict(d.pop("tax_amount"))

        _tax_exemption = d.pop("tax_exemption", UNSET)
        tax_exemption: InvoiceTaxBreakdownItemTaxExemption | Unset
        if isinstance(_tax_exemption, Unset):
            tax_exemption = UNSET
        else:
            tax_exemption = InvoiceTaxBreakdownItemTaxExemption.from_dict(
                _tax_exemption
            )

        invoice_tax_breakdown_item = cls(
            tax_code=tax_code,
            rate=rate,
            taxable_amount=taxable_amount,
            tax_amount=tax_amount,
            tax_exemption=tax_exemption,
        )

        invoice_tax_breakdown_item.additional_properties = d
        return invoice_tax_breakdown_item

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
