# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

T = TypeVar("T", bound="OrderPromisedDatesLinesItem")


@_attrs_define
class OrderPromisedDatesLinesItem:
    line_id: str
    """ A line with something still outstanding (nothing_outstanding). """
    promised_delivery_date: datetime.date

    def to_dict(self) -> dict[str, Any]:
        line_id = self.line_id

        promised_delivery_date = self.promised_delivery_date.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "line_id": line_id,
                "promised_delivery_date": promised_delivery_date,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        line_id = d.pop("line_id")

        promised_delivery_date = datetime.date.fromisoformat(
            d.pop("promised_delivery_date")
        )

        order_promised_dates_lines_item = cls(
            line_id=line_id,
            promised_delivery_date=promised_delivery_date,
        )

        return order_promised_dates_lines_item
