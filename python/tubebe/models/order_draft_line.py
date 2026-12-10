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
    from ..models.quantity import Quantity


T = TypeVar("T", bound="OrderDraftLine")


@_attrs_define
class OrderDraftLine:
    """One line of a draft. It names what to order and how much; it never holds a price."""

    line_id: str
    """ Line number or the caller's line key; no two lines of a draft share one. """
    product_id: str
    quantity: Quantity
    offer_id: str | Unset = UNSET
    """ The offer to price the line from when the order is placed. Without it the best offer the supplier makes you
    is taken, as POST /orders does. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        line_id = self.line_id

        product_id = self.product_id

        quantity = self.quantity.to_dict()

        offer_id = self.offer_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "line_id": line_id,
                "product_id": product_id,
                "quantity": quantity,
            }
        )
        if offer_id is not UNSET:
            field_dict["offer_id"] = offer_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.quantity import Quantity

        d = dict(src_dict)
        line_id = d.pop("line_id")

        product_id = d.pop("product_id")

        quantity = Quantity.from_dict(d.pop("quantity"))

        offer_id = d.pop("offer_id", UNSET)

        order_draft_line = cls(
            line_id=line_id,
            product_id=product_id,
            quantity=quantity,
            offer_id=offer_id,
        )

        order_draft_line.additional_properties = d
        return order_draft_line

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
