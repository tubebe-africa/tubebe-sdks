# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="StockItemCreate")


@_attrs_define
class StockItemCreate:
    """Start tracking a product at an outlet (for example to set a reorder point before the first count)."""

    location_id: str
    product_id: str
    reorder_point: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        location_id = self.location_id

        product_id = self.product_id

        reorder_point = self.reorder_point

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "location_id": location_id,
                "product_id": product_id,
            }
        )
        if reorder_point is not UNSET:
            field_dict["reorder_point"] = reorder_point

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        location_id = d.pop("location_id")

        product_id = d.pop("product_id")

        reorder_point = d.pop("reorder_point", UNSET)

        stock_item_create = cls(
            location_id=location_id,
            product_id=product_id,
            reorder_point=reorder_point,
        )

        return stock_item_create
