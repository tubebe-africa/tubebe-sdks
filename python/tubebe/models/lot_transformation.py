# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import (
    TYPE_CHECKING,
    Any,
    Literal,
    TypeVar,
    cast,
)

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.lot_transformation_kind import (
    LotTransformationKind,
    check_lot_transformation_kind,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.lot_quantity import LotQuantity


T = TypeVar("T", bound="LotTransformation")


@_attrs_define
class LotTransformation:
    id: str
    object_: Literal["lot_transformation"]
    kind: LotTransformationKind
    occurred_at: datetime.datetime
    inputs: list[LotQuantity]
    outputs: list[LotQuantity]
    location_id: None | str | Unset = UNSET
    note: None | str | Unset = UNSET
    recorded_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        object_ = self.object_

        kind: str = self.kind

        occurred_at = self.occurred_at.isoformat()

        inputs = []
        for inputs_item_data in self.inputs:
            inputs_item = inputs_item_data.to_dict()
            inputs.append(inputs_item)

        outputs = []
        for outputs_item_data in self.outputs:
            outputs_item = outputs_item_data.to_dict()
            outputs.append(outputs_item)

        location_id: None | str | Unset
        if isinstance(self.location_id, Unset):
            location_id = UNSET
        else:
            location_id = self.location_id

        note: None | str | Unset
        if isinstance(self.note, Unset):
            note = UNSET
        else:
            note = self.note

        recorded_at: str | Unset = UNSET
        if not isinstance(self.recorded_at, Unset):
            recorded_at = self.recorded_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "object": object_,
                "kind": kind,
                "occurred_at": occurred_at,
                "inputs": inputs,
                "outputs": outputs,
            }
        )
        if location_id is not UNSET:
            field_dict["location_id"] = location_id
        if note is not UNSET:
            field_dict["note"] = note
        if recorded_at is not UNSET:
            field_dict["recorded_at"] = recorded_at

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.lot_quantity import LotQuantity

        d = dict(src_dict)
        id = d.pop("id")

        object_ = cast(Literal["lot_transformation"], d.pop("object"))
        if object_ != "lot_transformation":
            raise ValueError(
                f"object must match const 'lot_transformation', got '{object_}'"
            )

        kind = check_lot_transformation_kind(d.pop("kind"))

        occurred_at = datetime.datetime.fromisoformat(d.pop("occurred_at"))

        inputs = []
        _inputs = d.pop("inputs")
        for inputs_item_data in _inputs:
            inputs_item = LotQuantity.from_dict(inputs_item_data)

            inputs.append(inputs_item)

        outputs = []
        _outputs = d.pop("outputs")
        for outputs_item_data in _outputs:
            outputs_item = LotQuantity.from_dict(outputs_item_data)

            outputs.append(outputs_item)

        def _parse_location_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        location_id = _parse_location_id(d.pop("location_id", UNSET))

        def _parse_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        note = _parse_note(d.pop("note", UNSET))

        _recorded_at = d.pop("recorded_at", UNSET)
        recorded_at: datetime.datetime | Unset
        if isinstance(_recorded_at, Unset):
            recorded_at = UNSET
        else:
            recorded_at = datetime.datetime.fromisoformat(_recorded_at)

        lot_transformation = cls(
            id=id,
            object_=object_,
            kind=kind,
            occurred_at=occurred_at,
            inputs=inputs,
            outputs=outputs,
            location_id=location_id,
            note=note,
            recorded_at=recorded_at,
        )

        lot_transformation.additional_properties = d
        return lot_transformation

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
