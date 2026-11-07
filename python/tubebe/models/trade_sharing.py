# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import (
    TYPE_CHECKING,
    Any,
    Literal,
    TypeVar,
    cast,
)

from attrs import define as _attrs_define
from typing_extensions import Self

if TYPE_CHECKING:
    from ..models.trade_sharing_data_item import TradeSharingDataItem


T = TypeVar("T", bound="TradeSharing")


@_attrs_define
class TradeSharing:
    """Who a trade you are party to is shared with, by either party (option B, CA-1): recipient, purpose, packages, dates,
    and the reads of this trade. Nothing about either party's other trades or grants.

    """

    object_: Literal["trade_sharing"]
    trade_id: str
    data: list[TradeSharingDataItem]

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_

        trade_id = self.trade_id

        data = []
        for data_item_data in self.data:
            data_item = data_item_data.to_dict()
            data.append(data_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "object": object_,
                "trade_id": trade_id,
                "data": data,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.trade_sharing_data_item import (
            TradeSharingDataItem,
        )

        d = dict(src_dict)
        object_ = cast(Literal["trade_sharing"], d.pop("object"))
        if object_ != "trade_sharing":
            raise ValueError(
                f"object must match const 'trade_sharing', got '{object_}'"
            )

        trade_id = d.pop("trade_id")

        data = []
        _data = d.pop("data")
        for data_item_data in _data:
            data_item = TradeSharingDataItem.from_dict(data_item_data)

            data.append(data_item)

        trade_sharing = cls(
            object_=object_,
            trade_id=trade_id,
            data=data,
        )

        return trade_sharing
