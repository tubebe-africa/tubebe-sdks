# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.lot_transformation_create_kind import (
    LotTransformationCreateKind,
    check_lot_transformation_create_kind,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.lot_create import LotCreate
    from ..models.lot_transformation_create_inputs_item import (
        LotTransformationCreateInputsItem,
    )


T = TypeVar("T", bound="LotTransformationCreate")


@_attrs_define
class LotTransformationCreate:
    """split: one input, two or more outputs; merge: two or more inputs, one output. Inputs are your lots (never more than
    a lot holds in total); outputs are new lots, created here (kind packed by default), inheriting the inputs' origin
    when they share one. Append-only: correct a mistake with another transformation.

    """

    kind: LotTransformationCreateKind
    inputs: list[LotTransformationCreateInputsItem]
    outputs: list[LotCreate]
    occurred_at: datetime.datetime | Unset = UNSET
    location_id: str | Unset = UNSET
    note: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        kind: str = self.kind

        inputs = []
        for inputs_item_data in self.inputs:
            inputs_item = inputs_item_data.to_dict()
            inputs.append(inputs_item)

        outputs = []
        for outputs_item_data in self.outputs:
            outputs_item = outputs_item_data.to_dict()
            outputs.append(outputs_item)

        occurred_at: str | Unset = UNSET
        if not isinstance(self.occurred_at, Unset):
            occurred_at = self.occurred_at.isoformat()

        location_id = self.location_id

        note = self.note

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "kind": kind,
                "inputs": inputs,
                "outputs": outputs,
            }
        )
        if occurred_at is not UNSET:
            field_dict["occurred_at"] = occurred_at
        if location_id is not UNSET:
            field_dict["location_id"] = location_id
        if note is not UNSET:
            field_dict["note"] = note

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.lot_create import LotCreate
        from ..models.lot_transformation_create_inputs_item import (
            LotTransformationCreateInputsItem,
        )

        d = dict(src_dict)
        kind = check_lot_transformation_create_kind(d.pop("kind"))

        inputs = []
        _inputs = d.pop("inputs")
        for inputs_item_data in _inputs:
            inputs_item = LotTransformationCreateInputsItem.from_dict(inputs_item_data)

            inputs.append(inputs_item)

        outputs = []
        _outputs = d.pop("outputs")
        for outputs_item_data in _outputs:
            outputs_item = LotCreate.from_dict(outputs_item_data)

            outputs.append(outputs_item)

        _occurred_at = d.pop("occurred_at", UNSET)
        occurred_at: datetime.datetime | Unset
        if isinstance(_occurred_at, Unset):
            occurred_at = UNSET
        else:
            occurred_at = datetime.datetime.fromisoformat(_occurred_at)

        location_id = d.pop("location_id", UNSET)

        note = d.pop("note", UNSET)

        lot_transformation_create = cls(
            kind=kind,
            inputs=inputs,
            outputs=outputs,
            occurred_at=occurred_at,
            location_id=location_id,
            note=note,
        )

        return lot_transformation_create
