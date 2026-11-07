# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.quantity import Quantity


T = TypeVar("T", bound="ConsignmentEventCreateLotsItem")


@_attrs_define
class ConsignmentEventCreateLotsItem:
    lot_id: str
    quantity: Quantity | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        lot_id = self.lot_id

        quantity: dict[str, Any] | Unset = UNSET
        if not isinstance(self.quantity, Unset):
            quantity = self.quantity.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "lot_id": lot_id,
            }
        )
        if quantity is not UNSET:
            field_dict["quantity"] = quantity

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.quantity import Quantity

        d = dict(src_dict)
        lot_id = d.pop("lot_id")

        _quantity = d.pop("quantity", UNSET)
        quantity: Quantity | Unset
        if isinstance(_quantity, Unset):
            quantity = UNSET
        else:
            quantity = Quantity.from_dict(_quantity)

        consignment_event_create_lots_item = cls(
            lot_id=lot_id,
            quantity=quantity,
        )

        return consignment_event_create_lots_item
