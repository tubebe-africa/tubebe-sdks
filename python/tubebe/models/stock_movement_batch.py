# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

if TYPE_CHECKING:
    from ..models.stock_movement_create import StockMovementCreate


T = TypeVar("T", bound="StockMovementBatch")


@_attrs_define
class StockMovementBatch:
    """An offline queue, in the order it was recorded. Each item is processed on its own."""

    movements: list[StockMovementCreate]

    def to_dict(self) -> dict[str, Any]:
        movements = []
        for movements_item_data in self.movements:
            movements_item = movements_item_data.to_dict()
            movements.append(movements_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "movements": movements,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.stock_movement_create import StockMovementCreate

        d = dict(src_dict)
        movements = []
        _movements = d.pop("movements")
        for movements_item_data in _movements:
            movements_item = StockMovementCreate.from_dict(movements_item_data)

            movements.append(movements_item)

        stock_movement_batch = cls(
            movements=movements,
        )

        return stock_movement_batch
