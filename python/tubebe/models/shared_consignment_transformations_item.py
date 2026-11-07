# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.shared_lot_ref import SharedLotRef
    from ..models.shared_place import SharedPlace


T = TypeVar("T", bound="SharedConsignmentTransformationsItem")


@_attrs_define
class SharedConsignmentTransformationsItem:
    id: str | Unset = UNSET
    kind: str | Unset = UNSET
    occurred_at: datetime.datetime | Unset = UNSET
    location: SharedPlace | Unset = UNSET
    inputs: list[SharedLotRef] | Unset = UNSET
    outputs: list[SharedLotRef] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        kind = self.kind

        occurred_at: str | Unset = UNSET
        if not isinstance(self.occurred_at, Unset):
            occurred_at = self.occurred_at.isoformat()

        location: dict[str, Any] | Unset = UNSET
        if not isinstance(self.location, Unset):
            location = self.location.to_dict()

        inputs: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.inputs, Unset):
            inputs = []
            for inputs_item_data in self.inputs:
                inputs_item = inputs_item_data.to_dict()
                inputs.append(inputs_item)

        outputs: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.outputs, Unset):
            outputs = []
            for outputs_item_data in self.outputs:
                outputs_item = outputs_item_data.to_dict()
                outputs.append(outputs_item)

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if kind is not UNSET:
            field_dict["kind"] = kind
        if occurred_at is not UNSET:
            field_dict["occurred_at"] = occurred_at
        if location is not UNSET:
            field_dict["location"] = location
        if inputs is not UNSET:
            field_dict["inputs"] = inputs
        if outputs is not UNSET:
            field_dict["outputs"] = outputs

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.shared_lot_ref import SharedLotRef
        from ..models.shared_place import SharedPlace

        d = dict(src_dict)
        id = d.pop("id", UNSET)

        kind = d.pop("kind", UNSET)

        _occurred_at = d.pop("occurred_at", UNSET)
        occurred_at: datetime.datetime | Unset
        if isinstance(_occurred_at, Unset):
            occurred_at = UNSET
        else:
            occurred_at = datetime.datetime.fromisoformat(_occurred_at)

        _location = d.pop("location", UNSET)
        location: SharedPlace | Unset
        if isinstance(_location, Unset):
            location = UNSET
        else:
            location = SharedPlace.from_dict(_location)

        _inputs = d.pop("inputs", UNSET)
        inputs: list[SharedLotRef] | Unset = UNSET
        if _inputs is not UNSET:
            inputs = []
            for inputs_item_data in _inputs:
                inputs_item = SharedLotRef.from_dict(inputs_item_data)

                inputs.append(inputs_item)

        _outputs = d.pop("outputs", UNSET)
        outputs: list[SharedLotRef] | Unset = UNSET
        if _outputs is not UNSET:
            outputs = []
            for outputs_item_data in _outputs:
                outputs_item = SharedLotRef.from_dict(outputs_item_data)

                outputs.append(outputs_item)

        shared_consignment_transformations_item = cls(
            id=id,
            kind=kind,
            occurred_at=occurred_at,
            location=location,
            inputs=inputs,
            outputs=outputs,
        )

        return shared_consignment_transformations_item
