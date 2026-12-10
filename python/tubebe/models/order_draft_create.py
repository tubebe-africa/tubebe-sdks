# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.order_draft_line import OrderDraftLine


T = TypeVar("T", bound="OrderDraftCreate")


@_attrs_define
class OrderDraftCreate:
    supplier_id: str
    """ Supplier organisation ID. """
    currency: str
    ship_to_location_id: str | Unset = UNSET
    """ An outlet of your own. """
    requested_delivery_date: datetime.date | Unset = UNSET
    lines: list[OrderDraftLine] | Unset = UNSET
    """ May be empty or left out. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        supplier_id = self.supplier_id

        currency = self.currency

        ship_to_location_id = self.ship_to_location_id

        requested_delivery_date: str | Unset = UNSET
        if not isinstance(self.requested_delivery_date, Unset):
            requested_delivery_date = self.requested_delivery_date.isoformat()

        lines: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.lines, Unset):
            lines = []
            for lines_item_data in self.lines:
                lines_item = lines_item_data.to_dict()
                lines.append(lines_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "supplier_id": supplier_id,
                "currency": currency,
            }
        )
        if ship_to_location_id is not UNSET:
            field_dict["ship_to_location_id"] = ship_to_location_id
        if requested_delivery_date is not UNSET:
            field_dict["requested_delivery_date"] = requested_delivery_date
        if lines is not UNSET:
            field_dict["lines"] = lines

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.order_draft_line import OrderDraftLine

        d = dict(src_dict)
        supplier_id = d.pop("supplier_id")

        currency = d.pop("currency")

        ship_to_location_id = d.pop("ship_to_location_id", UNSET)

        _requested_delivery_date = d.pop("requested_delivery_date", UNSET)
        requested_delivery_date: datetime.date | Unset
        if isinstance(_requested_delivery_date, Unset):
            requested_delivery_date = UNSET
        else:
            requested_delivery_date = datetime.date.fromisoformat(
                _requested_delivery_date
            )

        _lines = d.pop("lines", UNSET)
        lines: list[OrderDraftLine] | Unset = UNSET
        if _lines is not UNSET:
            lines = []
            for lines_item_data in _lines:
                lines_item = OrderDraftLine.from_dict(lines_item_data)

                lines.append(lines_item)

        order_draft_create = cls(
            supplier_id=supplier_id,
            currency=currency,
            ship_to_location_id=ship_to_location_id,
            requested_delivery_date=requested_delivery_date,
            lines=lines,
        )

        order_draft_create.additional_properties = d
        return order_draft_create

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
