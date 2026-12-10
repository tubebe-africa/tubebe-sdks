# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.order_draft_line import OrderDraftLine


T = TypeVar("T", bound="OrderDraftUpdate")


@_attrs_define
class OrderDraftUpdate:
    version: int
    """ The version you read. """
    lines: list[OrderDraftLine] | Unset = UNSET
    """ Replaces every line. """
    ship_to_location_id: None | str | Unset = UNSET
    """ An outlet of your own, or null for none. """
    requested_delivery_date: datetime.date | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        version = self.version

        lines: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.lines, Unset):
            lines = []
            for lines_item_data in self.lines:
                lines_item = lines_item_data.to_dict()
                lines.append(lines_item)

        ship_to_location_id: None | str | Unset
        if isinstance(self.ship_to_location_id, Unset):
            ship_to_location_id = UNSET
        else:
            ship_to_location_id = self.ship_to_location_id

        requested_delivery_date: None | str | Unset
        if isinstance(self.requested_delivery_date, Unset):
            requested_delivery_date = UNSET
        elif isinstance(self.requested_delivery_date, datetime.date):
            requested_delivery_date = self.requested_delivery_date.isoformat()
        else:
            requested_delivery_date = self.requested_delivery_date

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "version": version,
            }
        )
        if lines is not UNSET:
            field_dict["lines"] = lines
        if ship_to_location_id is not UNSET:
            field_dict["ship_to_location_id"] = ship_to_location_id
        if requested_delivery_date is not UNSET:
            field_dict["requested_delivery_date"] = requested_delivery_date

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.order_draft_line import OrderDraftLine

        d = dict(src_dict)
        version = d.pop("version")

        _lines = d.pop("lines", UNSET)
        lines: list[OrderDraftLine] | Unset = UNSET
        if _lines is not UNSET:
            lines = []
            for lines_item_data in _lines:
                lines_item = OrderDraftLine.from_dict(lines_item_data)

                lines.append(lines_item)

        def _parse_ship_to_location_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ship_to_location_id = _parse_ship_to_location_id(
            d.pop("ship_to_location_id", UNSET)
        )

        def _parse_requested_delivery_date(
            data: object,
        ) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                requested_delivery_date_type_0 = datetime.date.fromisoformat(data)

                return requested_delivery_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        requested_delivery_date = _parse_requested_delivery_date(
            d.pop("requested_delivery_date", UNSET)
        )

        order_draft_update = cls(
            version=version,
            lines=lines,
            ship_to_location_id=ship_to_location_id,
            requested_delivery_date=requested_delivery_date,
        )

        order_draft_update.additional_properties = d
        return order_draft_update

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
