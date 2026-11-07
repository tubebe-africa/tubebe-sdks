# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

if TYPE_CHECKING:
    from ..models.money import Money
    from ..models.quantity import Quantity


T = TypeVar("T", bound="SharedInvoiceLine")


@_attrs_define
class SharedInvoiceLine:
    line_id: str
    description: str
    quantity: Quantity
    unit_price: Money
    """ A monetary amount. `amount` is a decimal string, never a float. """
    line_total: Money
    """ A monetary amount. `amount` is a decimal string, never a float. """

    def to_dict(self) -> dict[str, Any]:
        line_id = self.line_id

        description = self.description

        quantity = self.quantity.to_dict()

        unit_price = self.unit_price.to_dict()

        line_total = self.line_total.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "line_id": line_id,
                "description": description,
                "quantity": quantity,
                "unit_price": unit_price,
                "line_total": line_total,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.money import Money
        from ..models.quantity import Quantity

        d = dict(src_dict)
        line_id = d.pop("line_id")

        description = d.pop("description")

        quantity = Quantity.from_dict(d.pop("quantity"))

        unit_price = Money.from_dict(d.pop("unit_price"))

        line_total = Money.from_dict(d.pop("line_total"))

        shared_invoice_line = cls(
            line_id=line_id,
            description=description,
            quantity=quantity,
            unit_price=unit_price,
            line_total=line_total,
        )

        return shared_invoice_line
