# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.tracking_milestone_type import (
    TrackingMilestoneType,
    check_tracking_milestone_type,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="TrackingMilestone")


@_attrs_define
class TrackingMilestone:
    type_: TrackingMilestoneType
    occurred_at: datetime.datetime
    place: str | Unset = UNSET
    """ A tracking report's place name; never coordinates. """
    reason: str | Unset = UNSET
    estimated_arrival_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_: str = self.type_

        occurred_at = self.occurred_at.isoformat()

        place = self.place

        reason = self.reason

        estimated_arrival_at: str | Unset = UNSET
        if not isinstance(self.estimated_arrival_at, Unset):
            estimated_arrival_at = self.estimated_arrival_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "type": type_,
                "occurred_at": occurred_at,
            }
        )
        if place is not UNSET:
            field_dict["place"] = place
        if reason is not UNSET:
            field_dict["reason"] = reason
        if estimated_arrival_at is not UNSET:
            field_dict["estimated_arrival_at"] = estimated_arrival_at

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        type_ = check_tracking_milestone_type(d.pop("type"))

        occurred_at = datetime.datetime.fromisoformat(d.pop("occurred_at"))

        place = d.pop("place", UNSET)

        reason = d.pop("reason", UNSET)

        _estimated_arrival_at = d.pop("estimated_arrival_at", UNSET)
        estimated_arrival_at: datetime.datetime | Unset
        if isinstance(_estimated_arrival_at, Unset):
            estimated_arrival_at = UNSET
        else:
            estimated_arrival_at = datetime.datetime.fromisoformat(
                _estimated_arrival_at
            )

        tracking_milestone = cls(
            type_=type_,
            occurred_at=occurred_at,
            place=place,
            reason=reason,
            estimated_arrival_at=estimated_arrival_at,
        )

        tracking_milestone.additional_properties = d
        return tracking_milestone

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
