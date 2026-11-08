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
    from ..models.order_accept_lines_item import OrderAcceptLinesItem


T = TypeVar("T", bound="OrderAccept")


@_attrs_define
class OrderAccept:
    promised_delivery_date: datetime.date | Unset = UNSET
    """ When you promise to deliver. """
    reserve_from_location_id: str | Unset = UNSET
    """ One of your outlets: every accepted line is reserved there (Inventory) at its accepted quantity, all or
    nothing (409 insufficient_available, whose errors[] name every line that cannot be held: field order_lines[n] is
    the line's position in the order's lines, the detail its line ID and what is available). Declined lines are not
    reserved. The reservations follow the order (reference order_id/line_id): what remains of them is released if
    the order is cancelled. Fulfil them when you despatch. Needs the inventory:write scope. An outlet whose stock of
    record is an external system is refused (422 stock_of_record_external: that system allocates on order.accepted,
    so accept without reserving), as is one being switched (422 stock_authority_switching). """
    note: str | Unset = UNSET
    """ A note to the buyer, for example what you left out or reduced and when it is back in stock. Shown on the
    order to both parties (acceptance_note) and carried in order.accepted. """
    lines: list[OrderAcceptLinesItem] | Unset = UNSET
    """ Omit to accept every line in full. Otherwise the listed lines take the given accepted quantity (0 declines a
    line) and unlisted lines are accepted in full. Accepting nothing is refused; reject the order instead. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        promised_delivery_date: str | Unset = UNSET
        if not isinstance(self.promised_delivery_date, Unset):
            promised_delivery_date = self.promised_delivery_date.isoformat()

        reserve_from_location_id = self.reserve_from_location_id

        note = self.note

        lines: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.lines, Unset):
            lines = []
            for lines_item_data in self.lines:
                lines_item = lines_item_data.to_dict()
                lines.append(lines_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if promised_delivery_date is not UNSET:
            field_dict["promised_delivery_date"] = promised_delivery_date
        if reserve_from_location_id is not UNSET:
            field_dict["reserve_from_location_id"] = reserve_from_location_id
        if note is not UNSET:
            field_dict["note"] = note
        if lines is not UNSET:
            field_dict["lines"] = lines

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.order_accept_lines_item import (
            OrderAcceptLinesItem,
        )

        d = dict(src_dict)
        _promised_delivery_date = d.pop("promised_delivery_date", UNSET)
        promised_delivery_date: datetime.date | Unset
        if isinstance(_promised_delivery_date, Unset):
            promised_delivery_date = UNSET
        else:
            promised_delivery_date = datetime.date.fromisoformat(
                _promised_delivery_date
            )

        reserve_from_location_id = d.pop("reserve_from_location_id", UNSET)

        note = d.pop("note", UNSET)

        _lines = d.pop("lines", UNSET)
        lines: list[OrderAcceptLinesItem] | Unset = UNSET
        if _lines is not UNSET:
            lines = []
            for lines_item_data in _lines:
                lines_item = OrderAcceptLinesItem.from_dict(lines_item_data)

                lines.append(lines_item)

        order_accept = cls(
            promised_delivery_date=promised_delivery_date,
            reserve_from_location_id=reserve_from_location_id,
            note=note,
            lines=lines,
        )

        order_accept.additional_properties = d
        return order_accept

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
