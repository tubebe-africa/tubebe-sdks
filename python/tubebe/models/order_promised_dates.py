# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.order_promised_dates_reason import (
    OrderPromisedDatesReason,
    check_order_promised_dates_reason,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.order_promised_dates_lines_item import OrderPromisedDatesLinesItem


T = TypeVar("T", bound="OrderPromisedDates")


@_attrs_define
class OrderPromisedDates:
    """Give promised_delivery_date, lines or both. Dates may not be in the past. Quantities never change here."""

    reason: OrderPromisedDatesReason
    promised_delivery_date: datetime.date | Unset = UNSET
    """ The order's new promised delivery date. """
    lines: list[OrderPromisedDatesLinesItem] | Unset = UNSET
    note: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        reason: str = self.reason

        promised_delivery_date: str | Unset = UNSET
        if not isinstance(self.promised_delivery_date, Unset):
            promised_delivery_date = self.promised_delivery_date.isoformat()

        lines: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.lines, Unset):
            lines = []
            for lines_item_data in self.lines:
                lines_item = lines_item_data.to_dict()
                lines.append(lines_item)

        note = self.note

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "reason": reason,
            }
        )
        if promised_delivery_date is not UNSET:
            field_dict["promised_delivery_date"] = promised_delivery_date
        if lines is not UNSET:
            field_dict["lines"] = lines
        if note is not UNSET:
            field_dict["note"] = note

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.order_promised_dates_lines_item import (
            OrderPromisedDatesLinesItem,
        )

        d = dict(src_dict)
        reason = check_order_promised_dates_reason(d.pop("reason"))

        _promised_delivery_date = d.pop("promised_delivery_date", UNSET)
        promised_delivery_date: datetime.date | Unset
        if isinstance(_promised_delivery_date, Unset):
            promised_delivery_date = UNSET
        else:
            promised_delivery_date = datetime.date.fromisoformat(
                _promised_delivery_date
            )

        _lines = d.pop("lines", UNSET)
        lines: list[OrderPromisedDatesLinesItem] | Unset = UNSET
        if _lines is not UNSET:
            lines = []
            for lines_item_data in _lines:
                lines_item = OrderPromisedDatesLinesItem.from_dict(lines_item_data)

                lines.append(lines_item)

        note = d.pop("note", UNSET)

        order_promised_dates = cls(
            reason=reason,
            promised_delivery_date=promised_delivery_date,
            lines=lines,
            note=note,
        )

        return order_promised_dates
