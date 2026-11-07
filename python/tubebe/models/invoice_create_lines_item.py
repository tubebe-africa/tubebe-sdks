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
    from ..models.invoice_create_lines_item_discount import (
        InvoiceCreateLinesItemDiscount,
    )
    from ..models.invoice_create_lines_item_tax_exemption import (
        InvoiceCreateLinesItemTaxExemption,
    )
    from ..models.money import Money
    from ..models.quantity import Quantity


T = TypeVar("T", bound="InvoiceCreateLinesItem")


@_attrs_define
class InvoiceCreateLinesItem:
    line_id: str
    description: str
    quantity: Quantity
    unit_price: Money
    """ A monetary amount. `amount` is a decimal string, never a float. """
    product_id: str | Unset = UNSET
    order_id: str | Unset = UNSET
    order_line_id: str | Unset = UNSET
    """ With order_id: the order line this line bills. A commercial invoice never bills more of an order line than
    its invoiceable quantity, counted over every invoice not void (drafts included) less issued credit notes: the
    delivered quantity, or the accepted one under invoice_basis accepted (422 exceeds_invoiceable_quantity on
    lines[n].quantity.value, DS-284; must_match_ordered_unit on lines[n].quantity.unit). Checked again when the
    invoice is issued. """
    tax_code: str | Unset = UNSET
    discount: InvoiceCreateLinesItemDiscount | Unset = UNSET
    """ A rate (percent of the line's gross) or an amount; never more than the gross (G6). """
    tax_exemption: InvoiceCreateLinesItemTaxExemption | Unset = UNSET
    """ Required when the tax class is A (exempt) or C (zero-rated) (G4). """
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

        discount: dict[str, Any] | Unset = UNSET
        if not isinstance(self.discount, Unset):
            discount = self.discount.to_dict()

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
        if discount is not UNSET:
            field_dict["discount"] = discount
        if tax_exemption is not UNSET:
            field_dict["tax_exemption"] = tax_exemption

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.invoice_create_lines_item_discount import (
            InvoiceCreateLinesItemDiscount,
        )
        from ..models.invoice_create_lines_item_tax_exemption import (
            InvoiceCreateLinesItemTaxExemption,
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

        _discount = d.pop("discount", UNSET)
        discount: InvoiceCreateLinesItemDiscount | Unset
        if isinstance(_discount, Unset):
            discount = UNSET
        else:
            discount = InvoiceCreateLinesItemDiscount.from_dict(_discount)

        _tax_exemption = d.pop("tax_exemption", UNSET)
        tax_exemption: InvoiceCreateLinesItemTaxExemption | Unset
        if isinstance(_tax_exemption, Unset):
            tax_exemption = UNSET
        else:
            tax_exemption = InvoiceCreateLinesItemTaxExemption.from_dict(_tax_exemption)

        invoice_create_lines_item = cls(
            line_id=line_id,
            description=description,
            quantity=quantity,
            unit_price=unit_price,
            product_id=product_id,
            order_id=order_id,
            order_line_id=order_line_id,
            tax_code=tax_code,
            discount=discount,
            tax_exemption=tax_exemption,
        )

        invoice_create_lines_item.additional_properties = d
        return invoice_create_lines_item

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
