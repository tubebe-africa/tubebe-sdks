# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.quantity import Quantity


T = TypeVar("T", bound="LotGenealogyLinksItem")


@_attrs_define
class LotGenealogyLinksItem:
    transformation_id: str | Unset = UNSET
    kind: str | Unset = UNSET
    occurred_at: datetime.datetime | Unset = UNSET
    input_lot_id: str | Unset = UNSET
    output_lot_id: str | Unset = UNSET
    input_quantity: Quantity | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        transformation_id = self.transformation_id

        kind = self.kind

        occurred_at: str | Unset = UNSET
        if not isinstance(self.occurred_at, Unset):
            occurred_at = self.occurred_at.isoformat()

        input_lot_id = self.input_lot_id

        output_lot_id = self.output_lot_id

        input_quantity: dict[str, Any] | Unset = UNSET
        if not isinstance(self.input_quantity, Unset):
            input_quantity = self.input_quantity.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if transformation_id is not UNSET:
            field_dict["transformation_id"] = transformation_id
        if kind is not UNSET:
            field_dict["kind"] = kind
        if occurred_at is not UNSET:
            field_dict["occurred_at"] = occurred_at
        if input_lot_id is not UNSET:
            field_dict["input_lot_id"] = input_lot_id
        if output_lot_id is not UNSET:
            field_dict["output_lot_id"] = output_lot_id
        if input_quantity is not UNSET:
            field_dict["input_quantity"] = input_quantity

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.quantity import Quantity

        d = dict(src_dict)
        transformation_id = d.pop("transformation_id", UNSET)

        kind = d.pop("kind", UNSET)

        _occurred_at = d.pop("occurred_at", UNSET)
        occurred_at: datetime.datetime | Unset
        if isinstance(_occurred_at, Unset):
            occurred_at = UNSET
        else:
            occurred_at = datetime.datetime.fromisoformat(_occurred_at)

        input_lot_id = d.pop("input_lot_id", UNSET)

        output_lot_id = d.pop("output_lot_id", UNSET)

        _input_quantity = d.pop("input_quantity", UNSET)
        input_quantity: Quantity | Unset
        if isinstance(_input_quantity, Unset):
            input_quantity = UNSET
        else:
            input_quantity = Quantity.from_dict(_input_quantity)

        lot_genealogy_links_item = cls(
            transformation_id=transformation_id,
            kind=kind,
            occurred_at=occurred_at,
            input_lot_id=input_lot_id,
            output_lot_id=output_lot_id,
            input_quantity=input_quantity,
        )

        lot_genealogy_links_item.additional_properties = d
        return lot_genealogy_links_item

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
