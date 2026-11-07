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
    from ..models.invoice_line_discount import InvoiceLineDiscount
    from ..models.invoice_line_tax_exemption import InvoiceLineTaxExemption
    from ..models.money import Money
    from ..models.quantity import Quantity


T = TypeVar("T", bound="InvoiceLine")


@_attrs_define
class InvoiceLine:
    line_id: str
    description: str
    quantity: Quantity
    unit_price: Money
    """ A monetary amount. `amount` is a decimal string, never a float. """
    product_id: str | Unset = UNSET
    order_id: str | Unset = UNSET
    order_line_id: str | Unset = UNSET
    tax_code: str | Unset = UNSET
    """ eTIMS tax class (for example B = 16% VAT). """
    tax_rate: str | Unset = UNSET
    """ Percent, e.g. "16" (G3; UBL BT-152). """
    gross_amount: Money | Unset = UNSET
    """ A monetary amount. `amount` is a decimal string, never a float. """
    discount: InvoiceLineDiscount | Unset = UNSET
    line_total: Money | Unset = UNSET
    """ A monetary amount. `amount` is a decimal string, never a float. """
    tax_amount: Money | Unset = UNSET
    """ A monetary amount. `amount` is a decimal string, never a float. """
    tax_exemption: InvoiceLineTaxExemption | Unset = UNSET
    """ Stated for exempt (A) and zero-rated (C) supplies (G4). """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        line_id = self.line_id

        description = self.description

        quantity = self.quantity.to_dict()

        unit_price = self.unit_price.to_dict()

        product_id = self.product_id

        order_id = self.order_id

        order_line_id = self.order_line_id

        tax_code = self.tax_code

        tax_rate = self.tax_rate

        gross_amount: dict[str, Any] | Unset = UNSET
        if not isinstance(self.gross_amount, Unset):
            gross_amount = self.gross_amount.to_dict()

        discount: dict[str, Any] | Unset = UNSET
        if not isinstance(self.discount, Unset):
            discount = self.discount.to_dict()

        line_total: dict[str, Any] | Unset = UNSET
        if not isinstance(self.line_total, Unset):
            line_total = self.line_total.to_dict()

        tax_amount: dict[str, Any] | Unset = UNSET
        if not isinstance(self.tax_amount, Unset):
            tax_amount = self.tax_amount.to_dict()

        tax_exemption: dict[str, Any] | Unset = UNSET
        if not isinstance(self.tax_exemption, Unset):
            tax_exemption = self.tax_exemption.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "line_id": line_id,
                "description": description,
                "quantity": quantity,
                "unit_price": unit_price,
            }
        )
        if product_id is not UNSET:
            field_dict["product_id"] = product_id
        if order_id is not UNSET:
            field_dict["order_id"] = order_id
        if order_line_id is not UNSET:
            field_dict["order_line_id"] = order_line_id
        if tax_code is not UNSET:
            field_dict["tax_code"] = tax_code
        if tax_rate is not UNSET:
            field_dict["tax_rate"] = tax_rate
        if gross_amount is not UNSET:
            field_dict["gross_amount"] = gross_amount
        if discount is not UNSET:
            field_dict["discount"] = discount
        if line_total is not UNSET:
            field_dict["line_total"] = line_total
        if tax_amount is not UNSET:
            field_dict["tax_amount"] = tax_amount
        if tax_exemption is not UNSET:
            field_dict["tax_exemption"] = tax_exemption

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.invoice_line_discount import InvoiceLineDiscount
        from ..models.invoice_line_tax_exemption import (
            InvoiceLineTaxExemption,
        )
        from ..models.money import Money
        from ..models.quantity import Quantity

        d = dict(src_dict)
        line_id = d.pop("line_id")

        description = d.pop("description")

        quantity = Quantity.from_dict(d.pop("quantity"))

        unit_price = Money.from_dict(d.pop("unit_price"))

        product_id = d.pop("product_id", UNSET)

        order_id = d.pop("order_id", UNSET)

        order_line_id = d.pop("order_line_id", UNSET)

        tax_code = d.pop("tax_code", UNSET)

        tax_rate = d.pop("tax_rate", UNSET)

        _gross_amount = d.pop("gross_amount", UNSET)
        gross_amount: Money | Unset
        if isinstance(_gross_amount, Unset):
            gross_amount = UNSET
        else:
            gross_amount = Money.from_dict(_gross_amount)

        _discount = d.pop("discount", UNSET)
        discount: InvoiceLineDiscount | Unset
        if isinstance(_discount, Unset):
            discount = UNSET
        else:
            discount = InvoiceLineDiscount.from_dict(_discount)

        _line_total = d.pop("line_total", UNSET)
        line_total: Money | Unset
        if isinstance(_line_total, Unset):
            line_total = UNSET
        else:
            line_total = Money.from_dict(_line_total)

        _tax_amount = d.pop("tax_amount", UNSET)
        tax_amount: Money | Unset
        if isinstance(_tax_amount, Unset):
            tax_amount = UNSET
        else:
            tax_amount = Money.from_dict(_tax_amount)

        _tax_exemption = d.pop("tax_exemption", UNSET)
        tax_exemption: InvoiceLineTaxExemption | Unset
        if isinstance(_tax_exemption, Unset):
            tax_exemption = UNSET
        else:
            tax_exemption = InvoiceLineTaxExemption.from_dict(_tax_exemption)

        invoice_line = cls(
            line_id=line_id,
            description=description,
            quantity=quantity,
            unit_price=unit_price,
            product_id=product_id,
            order_id=order_id,
            order_line_id=order_line_id,
            tax_code=tax_code,
            tax_rate=tax_rate,
            gross_amount=gross_amount,
            discount=discount,
            line_total=line_total,
            tax_amount=tax_amount,
            tax_exemption=tax_exemption,
        )

        invoice_line.additional_properties = d
        return invoice_line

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
