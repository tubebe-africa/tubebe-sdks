# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.tracking_event_create_reason import (
    TrackingEventCreateReason,
    check_tracking_event_create_reason,
)
from ..models.tracking_event_create_type import (
    TrackingEventCreateType,
    check_tracking_event_create_type,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="TrackingEventCreate")


@_attrs_define
class TrackingEventCreate:
    """in_transit moves a dispatched (or exception) shipment to in_transit; delayed keeps the status (a dispatched one
    becomes in_transit); exception puts it in exception. delayed and exception need a reason.

    """

    type_: TrackingEventCreateType
    reason: TrackingEventCreateReason | Unset = UNSET
    place: str | Unset = UNSET
    """ A town, depot or landmark; not coordinates. """
    estimated_arrival_at: datetime.datetime | Unset = UNSET
    """ A new arrival estimate; it also becomes the shipment's estimated_delivery_at. """
    note: str | Unset = UNSET
    occurred_at: datetime.datetime | Unset = UNSET
    """ Defaults to now. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_: str = self.type_

        reason: str | Unset = UNSET
        if not isinstance(self.reason, Unset):
            reason = self.reason

        place = self.place

        estimated_arrival_at: str | Unset = UNSET
        if not isinstance(self.estimated_arrival_at, Unset):
            estimated_arrival_at = self.estimated_arrival_at.isoformat()

        note = self.note

        occurred_at: str | Unset = UNSET
        if not isinstance(self.occurred_at, Unset):
            occurred_at = self.occurred_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "type": type_,
            }
        )
        if reason is not UNSET:
            field_dict["reason"] = reason
        if place is not UNSET:
            field_dict["place"] = place
        if estimated_arrival_at is not UNSET:
            field_dict["estimated_arrival_at"] = estimated_arrival_at
        if note is not UNSET:
            field_dict["note"] = note
        if occurred_at is not UNSET:
            field_dict["occurred_at"] = occurred_at

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        type_ = check_tracking_event_create_type(d.pop("type"))

        _reason = d.pop("reason", UNSET)
        reason: TrackingEventCreateReason | Unset
        if isinstance(_reason, Unset):
            reason = UNSET
        else:
            reason = check_tracking_event_create_reason(_reason)

        place = d.pop("place", UNSET)

        _estimated_arrival_at = d.pop("estimated_arrival_at", UNSET)
        estimated_arrival_at: datetime.datetime | Unset
        if isinstance(_estimated_arrival_at, Unset):
            estimated_arrival_at = UNSET
        else:
            estimated_arrival_at = datetime.datetime.fromisoformat(
                _estimated_arrival_at
            )

        note = d.pop("note", UNSET)

        _occurred_at = d.pop("occurred_at", UNSET)
        occurred_at: datetime.datetime | Unset
        if isinstance(_occurred_at, Unset):
            occurred_at = UNSET
        else:
            occurred_at = datetime.datetime.fromisoformat(_occurred_at)

        tracking_event_create = cls(
            type_=type_,
            reason=reason,
            place=place,
            estimated_arrival_at=estimated_arrival_at,
            note=note,
            occurred_at=occurred_at,
        )

        tracking_event_create.additional_properties = d
        return tracking_event_create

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
