# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

if TYPE_CHECKING:
    from ..models.quantity import Quantity


T = TypeVar("T", bound="RecallQuarantineMovementsItem")


@_attrs_define
class RecallQuarantineMovementsItem:
    movement_id: str
    location_id: str
    product_id: str
    batch: str
    quantity: Quantity
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        movement_id = self.movement_id

        location_id = self.location_id

        product_id = self.product_id

        batch = self.batch

        quantity = self.quantity.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "movement_id": movement_id,
                "location_id": location_id,
                "product_id": product_id,
                "batch": batch,
                "quantity": quantity,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.quantity import Quantity

        d = dict(src_dict)
        movement_id = d.pop("movement_id")

        location_id = d.pop("location_id")

        product_id = d.pop("product_id")

        batch = d.pop("batch")

        quantity = Quantity.from_dict(d.pop("quantity"))

        recall_quarantine_movements_item = cls(
            movement_id=movement_id,
            location_id=location_id,
            product_id=product_id,
            batch=batch,
            quantity=quantity,
        )

        recall_quarantine_movements_item.additional_properties = d
        return recall_quarantine_movements_item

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
