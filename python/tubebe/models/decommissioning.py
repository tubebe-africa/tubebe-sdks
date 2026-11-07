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

from ..models.decommissioning_reason import (
    DecommissioningReason,
    check_decommissioning_reason,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.rejection import Rejection


T = TypeVar("T", bound="Decommissioning")


@_attrs_define
class Decommissioning:
    """Serials taken out of the supply chain by the brand owner. A commissioned serial becomes decommissioned; an issued
    one that was never applied (a scrapped label) becomes voided. Dispensing is recorded by the dispenser's
    verification, not here.

    """

    id: str
    object_: Literal["decommissioning"]
    gtin: str
    reason: DecommissioningReason
    operation_id: str
    requested: int
    decommissioned: int
    voided: int
    rejected: list[Rejection]
    occurred_at: datetime.datetime
    created_at: datetime.datetime
    note: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        object_ = self.object_

        gtin = self.gtin

        reason: str = self.reason

        operation_id = self.operation_id

        requested = self.requested

        decommissioned = self.decommissioned

        voided = self.voided

        rejected = []
        for rejected_item_data in self.rejected:
            rejected_item = rejected_item_data.to_dict()
            rejected.append(rejected_item)

        occurred_at = self.occurred_at.isoformat()

        created_at = self.created_at.isoformat()

        note: None | str | Unset
        if isinstance(self.note, Unset):
            note = UNSET
        else:
            note = self.note

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "object": object_,
                "gtin": gtin,
                "reason": reason,
                "operation_id": operation_id,
                "requested": requested,
                "decommissioned": decommissioned,
                "voided": voided,
                "rejected": rejected,
                "occurred_at": occurred_at,
                "created_at": created_at,
            }
        )
        if note is not UNSET:
            field_dict["note"] = note

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.rejection import Rejection

        d = dict(src_dict)
        id = d.pop("id")

        object_ = cast(Literal["decommissioning"], d.pop("object"))
        if object_ != "decommissioning":
            raise ValueError(
                f"object must match const 'decommissioning', got '{object_}'"
            )

        gtin = d.pop("gtin")

        reason = check_decommissioning_reason(d.pop("reason"))

        operation_id = d.pop("operation_id")

        requested = d.pop("requested")

        decommissioned = d.pop("decommissioned")

        voided = d.pop("voided")

        rejected = []
        _rejected = d.pop("rejected")
        for rejected_item_data in _rejected:
            rejected_item = Rejection.from_dict(rejected_item_data)

            rejected.append(rejected_item)

        occurred_at = datetime.datetime.fromisoformat(d.pop("occurred_at"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        def _parse_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        note = _parse_note(d.pop("note", UNSET))

        decommissioning = cls(
            id=id,
            object_=object_,
            gtin=gtin,
            reason=reason,
            operation_id=operation_id,
            requested=requested,
            decommissioned=decommissioned,
            voided=voided,
            rejected=rejected,
            occurred_at=occurred_at,
            created_at=created_at,
            note=note,
        )

        decommissioning.additional_properties = d
        return decommissioning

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
