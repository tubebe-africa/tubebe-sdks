# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import (
    Any,
    Literal,
    TypeVar,
    cast,
)

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.tracking_event_reason import (
    TrackingEventReason,
    check_tracking_event_reason,
)
from ..models.tracking_event_type import TrackingEventType, check_tracking_event_type
from ..types import UNSET, Unset

T = TypeVar("T", bound="TrackingEvent")


@_attrs_define
class TrackingEvent:
    """A progress report between dispatch and delivery (EPCIS biz_step transporting). The position is a place name, never
    GPS.

    """

    id: str
    object_: Literal["tracking_event"]
    shipment_id: str
    recorded_by: str
    type_: TrackingEventType
    occurred_at: datetime.datetime
    created_at: datetime.datetime
    reason: TrackingEventReason | Unset = UNSET
    place: str | Unset = UNSET
    estimated_arrival_at: datetime.datetime | Unset = UNSET
    note: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        object_ = self.object_

        shipment_id = self.shipment_id

        recorded_by = self.recorded_by

        type_: str = self.type_

        occurred_at = self.occurred_at.isoformat()

        created_at = self.created_at.isoformat()

        reason: str | Unset = UNSET
        if not isinstance(self.reason, Unset):
            reason = self.reason

        place = self.place

        estimated_arrival_at: str | Unset = UNSET
        if not isinstance(self.estimated_arrival_at, Unset):
            estimated_arrival_at = self.estimated_arrival_at.isoformat()

        note = self.note

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "object": object_,
                "shipment_id": shipment_id,
                "recorded_by": recorded_by,
                "type": type_,
                "occurred_at": occurred_at,
                "created_at": created_at,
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

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        object_ = cast(Literal["tracking_event"], d.pop("object"))
        if object_ != "tracking_event":
            raise ValueError(
                f"object must match const 'tracking_event', got '{object_}'"
            )

        shipment_id = d.pop("shipment_id")

        recorded_by = d.pop("recorded_by")

        type_ = check_tracking_event_type(d.pop("type"))

        occurred_at = datetime.datetime.fromisoformat(d.pop("occurred_at"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        _reason = d.pop("reason", UNSET)
        reason: TrackingEventReason | Unset
        if isinstance(_reason, Unset):
            reason = UNSET
        else:
            reason = check_tracking_event_reason(_reason)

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

        tracking_event = cls(
            id=id,
            object_=object_,
            shipment_id=shipment_id,
            recorded_by=recorded_by,
            type_=type_,
            occurred_at=occurred_at,
            created_at=created_at,
            reason=reason,
            place=place,
            estimated_arrival_at=estimated_arrival_at,
            note=note,
        )

        tracking_event.additional_properties = d
        return tracking_event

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
