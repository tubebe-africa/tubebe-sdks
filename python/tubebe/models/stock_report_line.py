# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

T = TypeVar("T", bound="StockReportLine")


@_attrs_define
class StockReportLine:
    item_code: None | str
    """ The product's registered eTIMS item code; null when it has none (skipped). """
    name: str
    quantity: str
    """ Exact decimal in the quantity unit, never negative: the KRA type says the direction. """
    quantity_unit: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        item_code: None | str
        item_code = self.item_code

        name = self.name

        quantity = self.quantity

        quantity_unit = self.quantity_unit

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "item_code": item_code,
                "name": name,
                "quantity": quantity,
                "quantity_unit": quantity_unit,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)

        def _parse_item_code(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        item_code = _parse_item_code(d.pop("item_code"))

        name = d.pop("name")

        quantity = d.pop("quantity")

        quantity_unit = d.pop("quantity_unit")

        stock_report_line = cls(
            item_code=item_code,
            name=name,
            quantity=quantity,
            quantity_unit=quantity_unit,
        )

        stock_report_line.additional_properties = d
        return stock_report_line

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
