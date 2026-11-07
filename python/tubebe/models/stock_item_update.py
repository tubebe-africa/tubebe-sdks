# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from typing_extensions import Self

T = TypeVar("T", bound="StockItemUpdate")


@_attrs_define
class StockItemUpdate:
    reorder_point: None | str
    """ null removes the reorder point. """

    def to_dict(self) -> dict[str, Any]:
        reorder_point: None | str
        reorder_point = self.reorder_point

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "reorder_point": reorder_point,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)

        def _parse_reorder_point(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        reorder_point = _parse_reorder_point(d.pop("reorder_point"))

        stock_item_update = cls(
            reorder_point=reorder_point,
        )

        return stock_item_update
