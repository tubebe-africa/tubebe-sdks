# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

if TYPE_CHECKING:
    from ..models.quantity import Quantity


T = TypeVar("T", bound="LotTransformationCreateInputsItem")


@_attrs_define
class LotTransformationCreateInputsItem:
    lot_id: str
    quantity: Quantity

    def to_dict(self) -> dict[str, Any]:
        lot_id = self.lot_id

        quantity = self.quantity.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "lot_id": lot_id,
                "quantity": quantity,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.quantity import Quantity

        d = dict(src_dict)
        lot_id = d.pop("lot_id")

        quantity = Quantity.from_dict(d.pop("quantity"))

        lot_transformation_create_inputs_item = cls(
            lot_id=lot_id,
            quantity=quantity,
        )

        return lot_transformation_create_inputs_item
