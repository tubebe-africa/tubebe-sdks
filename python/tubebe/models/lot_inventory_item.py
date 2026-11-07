# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.lot_inventory_item_on_hand import LotInventoryItemOnHand


T = TypeVar("T", bound="LotInventoryItem")


@_attrs_define
class LotInventoryItem:
    location_id: str | Unset = UNSET
    on_hand: LotInventoryItemOnHand | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        location_id = self.location_id

        on_hand: dict[str, Any] | Unset = UNSET
        if not isinstance(self.on_hand, Unset):
            on_hand = self.on_hand.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if location_id is not UNSET:
            field_dict["location_id"] = location_id
        if on_hand is not UNSET:
            field_dict["on_hand"] = on_hand

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.lot_inventory_item_on_hand import (
            LotInventoryItemOnHand,
        )

        d = dict(src_dict)
        location_id = d.pop("location_id", UNSET)

        _on_hand = d.pop("on_hand", UNSET)
        on_hand: LotInventoryItemOnHand | Unset
        if isinstance(_on_hand, Unset):
            on_hand = UNSET
        else:
            on_hand = LotInventoryItemOnHand.from_dict(_on_hand)

        lot_inventory_item = cls(
            location_id=location_id,
            on_hand=on_hand,
        )

        lot_inventory_item.additional_properties = d
        return lot_inventory_item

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
