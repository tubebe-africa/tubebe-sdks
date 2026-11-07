# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from typing_extensions import Self

if TYPE_CHECKING:
    from ..models.shared_trade_summary import SharedTradeSummary
    from ..models.shared_under import SharedUnder


T = TypeVar("T", bound="SharedTradeList")


@_attrs_define
class SharedTradeList:
    shared_under: SharedUnder
    """ The grant a shared answer is given under. """
    as_of: datetime.datetime
    data: list[SharedTradeSummary]
    has_more: bool
    next_cursor: None | str

    def to_dict(self) -> dict[str, Any]:
        shared_under = self.shared_under.to_dict()

        as_of = self.as_of.isoformat()

        data = []
        for data_item_data in self.data:
            data_item = data_item_data.to_dict()
            data.append(data_item)

        has_more = self.has_more

        next_cursor: None | str
        next_cursor = self.next_cursor

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "shared_under": shared_under,
                "as_of": as_of,
                "data": data,
                "has_more": has_more,
                "next_cursor": next_cursor,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.shared_trade_summary import SharedTradeSummary
        from ..models.shared_under import SharedUnder

        d = dict(src_dict)
        shared_under = SharedUnder.from_dict(d.pop("shared_under"))

        as_of = datetime.datetime.fromisoformat(d.pop("as_of"))

        data = []
        _data = d.pop("data")
        for data_item_data in _data:
            data_item = SharedTradeSummary.from_dict(data_item_data)

            data.append(data_item)

        has_more = d.pop("has_more")

        def _parse_next_cursor(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        next_cursor = _parse_next_cursor(d.pop("next_cursor"))

        shared_trade_list = cls(
            shared_under=shared_under,
            as_of=as_of,
            data=data,
            has_more=has_more,
            next_cursor=next_cursor,
        )

        return shared_trade_list
