# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

T = TypeVar("T", bound="PurchaseLine")


@_attrs_define
class PurchaseLine:
    seq: int
    item_code: str
    """ The supplier's item code. """
    item_class: str
    name: str
    package_unit: str
    package_quantity: str
    """ Exact decimal. """
    quantity_unit: str
    quantity: str
    """ Exact decimal. """
    unit_price: str
    """ Exact decimal (KES). """
    supply_amount: str
    discount_amount: str
    tax_code: str
    taxable_amount: str
    tax_amount: str
    total_amount: str
    product_id: None | str
    """ Your product it is mapped to (once confirmed). """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        seq = self.seq

        item_code = self.item_code

        item_class = self.item_class

        name = self.name

        package_unit = self.package_unit

        package_quantity = self.package_quantity

        quantity_unit = self.quantity_unit

        quantity = self.quantity

        unit_price = self.unit_price

        supply_amount = self.supply_amount

        discount_amount = self.discount_amount

        tax_code = self.tax_code

        taxable_amount = self.taxable_amount

        tax_amount = self.tax_amount

        total_amount = self.total_amount

        product_id: None | str
        product_id = self.product_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "seq": seq,
                "item_code": item_code,
                "item_class": item_class,
                "name": name,
                "package_unit": package_unit,
                "package_quantity": package_quantity,
                "quantity_unit": quantity_unit,
                "quantity": quantity,
                "unit_price": unit_price,
                "supply_amount": supply_amount,
                "discount_amount": discount_amount,
                "tax_code": tax_code,
                "taxable_amount": taxable_amount,
                "tax_amount": tax_amount,
                "total_amount": total_amount,
                "product_id": product_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        seq = d.pop("seq")

        item_code = d.pop("item_code")

        item_class = d.pop("item_class")

        name = d.pop("name")

        package_unit = d.pop("package_unit")

        package_quantity = d.pop("package_quantity")

        quantity_unit = d.pop("quantity_unit")

        quantity = d.pop("quantity")

        unit_price = d.pop("unit_price")

        supply_amount = d.pop("supply_amount")

        discount_amount = d.pop("discount_amount")

        tax_code = d.pop("tax_code")

        taxable_amount = d.pop("taxable_amount")

        tax_amount = d.pop("tax_amount")

        total_amount = d.pop("total_amount")

        def _parse_product_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        product_id = _parse_product_id(d.pop("product_id"))

        purchase_line = cls(
            seq=seq,
            item_code=item_code,
            item_class=item_class,
            name=name,
            package_unit=package_unit,
            package_quantity=package_quantity,
            quantity_unit=quantity_unit,
            quantity=quantity,
            unit_price=unit_price,
            supply_amount=supply_amount,
            discount_amount=discount_amount,
            tax_code=tax_code,
            taxable_amount=taxable_amount,
            tax_amount=tax_amount,
            total_amount=total_amount,
            product_id=product_id,
        )

        purchase_line.additional_properties = d
        return purchase_line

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
