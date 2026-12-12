# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

if TYPE_CHECKING:
    from ..models.carriage_quote_line import CarriageQuoteLine
    from ..models.delivery_price_vat import DeliveryPriceVAT
    from ..models.money import Money


T = TypeVar("T", bound="CarriagePrice")


@_attrs_define
class CarriagePrice:
    """The carrier's price for carrying the shipment."""

    subtotal: Money
    """ A monetary amount. `amount` is a decimal string, never a float. """
    vat: DeliveryPriceVAT
    total: Money
    """ A monetary amount. `amount` is a decimal string, never a float. """
    lines: list[CarriageQuoteLine]
    """ Only the lines the carrier chose to show; it may show none. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        subtotal = self.subtotal.to_dict()

        vat = self.vat.to_dict()

        total = self.total.to_dict()

        lines = []
        for lines_item_data in self.lines:
            lines_item = lines_item_data.to_dict()
            lines.append(lines_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "subtotal": subtotal,
                "vat": vat,
                "total": total,
                "lines": lines,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.carriage_quote_line import CarriageQuoteLine
        from ..models.delivery_price_vat import DeliveryPriceVAT
        from ..models.money import Money

        d = dict(src_dict)
        subtotal = Money.from_dict(d.pop("subtotal"))

        vat = DeliveryPriceVAT.from_dict(d.pop("vat"))

        total = Money.from_dict(d.pop("total"))

        lines = []
        _lines = d.pop("lines")
        for lines_item_data in _lines:
            lines_item = CarriageQuoteLine.from_dict(lines_item_data)

            lines.append(lines_item)

        carriage_price = cls(
            subtotal=subtotal,
            vat=vat,
            total=total,
            lines=lines,
        )

        carriage_price.additional_properties = d
        return carriage_price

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
