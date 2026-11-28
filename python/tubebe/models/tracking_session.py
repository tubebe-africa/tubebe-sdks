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

from ..models.tracking_session_end_reason import (
    TrackingSessionEndReason,
    check_tracking_session_end_reason,
)
from ..models.tracking_session_status import (
    TrackingSessionStatus,
    check_tracking_session_status,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="TrackingSession")


@_attrs_define
class TrackingSession:
    """A live tracking session of a shipment (Start delivery to its end) as every party sees it: its route summary, never a
    position, and not who drives. Ends at proof of delivery (delivered, failed), Stop (stopped), cancellation
    (cancelled), the carrier switching sharing off (sharing_off) or 12 hours after it started (expired).

    """

    id: str
    object_: Literal["tracking_session"]
    shipment_id: str
    carrier_id: str
    """ The organisation that drives the shipment (its carrier, or its shipper when no carrier is named). """
    status: TrackingSessionStatus
    started_at: datetime.datetime
    expires_at: datetime.datetime
    """ started_at + 12 hours: an open session ends then (expired). """
    sample_count: int
    """ Samples accepted (suspect ones included). """
    suspect_count: int
    """ Samples kept but marked suspect (an implied speed above 200 km/h); never shown. """
    distance_m: int
    """ Straight-line distance between plausible samples, in metres. """
    longest_gap_s: int
    """ The longest time between two accepted samples, in seconds. """
    ended_at: datetime.datetime | Unset = UNSET
    end_reason: TrackingSessionEndReason | Unset = UNSET
    last_sample_at: datetime.datetime | Unset = UNSET
    samples_deleted_at: datetime.datetime | Unset = UNSET
    """ When the samples were deleted (24 hours after the end); the summary stays. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        object_ = self.object_

        shipment_id = self.shipment_id

        carrier_id = self.carrier_id

        status: str = self.status

        started_at = self.started_at.isoformat()

        expires_at = self.expires_at.isoformat()

        sample_count = self.sample_count

        suspect_count = self.suspect_count

        distance_m = self.distance_m

        longest_gap_s = self.longest_gap_s

        ended_at: str | Unset = UNSET
        if not isinstance(self.ended_at, Unset):
            ended_at = self.ended_at.isoformat()

        end_reason: str | Unset = UNSET
        if not isinstance(self.end_reason, Unset):
            end_reason = self.end_reason

        last_sample_at: str | Unset = UNSET
        if not isinstance(self.last_sample_at, Unset):
            last_sample_at = self.last_sample_at.isoformat()

        samples_deleted_at: str | Unset = UNSET
        if not isinstance(self.samples_deleted_at, Unset):
            samples_deleted_at = self.samples_deleted_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "object": object_,
                "shipment_id": shipment_id,
                "carrier_id": carrier_id,
                "status": status,
                "started_at": started_at,
                "expires_at": expires_at,
                "sample_count": sample_count,
                "suspect_count": suspect_count,
                "distance_m": distance_m,
                "longest_gap_s": longest_gap_s,
            }
        )
        if ended_at is not UNSET:
            field_dict["ended_at"] = ended_at
        if end_reason is not UNSET:
            field_dict["end_reason"] = end_reason
        if last_sample_at is not UNSET:
            field_dict["last_sample_at"] = last_sample_at
        if samples_deleted_at is not UNSET:
            field_dict["samples_deleted_at"] = samples_deleted_at

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        object_ = cast(Literal["tracking_session"], d.pop("object"))
        if object_ != "tracking_session":
            raise ValueError(
                f"object must match const 'tracking_session', got '{object_}'"
            )

        shipment_id = d.pop("shipment_id")

        carrier_id = d.pop("carrier_id")

        status = check_tracking_session_status(d.pop("status"))

        started_at = datetime.datetime.fromisoformat(d.pop("started_at"))

        expires_at = datetime.datetime.fromisoformat(d.pop("expires_at"))

        sample_count = d.pop("sample_count")

        suspect_count = d.pop("suspect_count")

        distance_m = d.pop("distance_m")

        longest_gap_s = d.pop("longest_gap_s")

        _ended_at = d.pop("ended_at", UNSET)
        ended_at: datetime.datetime | Unset
        if isinstance(_ended_at, Unset):
            ended_at = UNSET
        else:
            ended_at = datetime.datetime.fromisoformat(_ended_at)

        _end_reason = d.pop("end_reason", UNSET)
        end_reason: TrackingSessionEndReason | Unset
        if isinstance(_end_reason, Unset):
            end_reason = UNSET
        else:
            end_reason = check_tracking_session_end_reason(_end_reason)

        _last_sample_at = d.pop("last_sample_at", UNSET)
        last_sample_at: datetime.datetime | Unset
        if isinstance(_last_sample_at, Unset):
            last_sample_at = UNSET
        else:
            last_sample_at = datetime.datetime.fromisoformat(_last_sample_at)

        _samples_deleted_at = d.pop("samples_deleted_at", UNSET)
        samples_deleted_at: datetime.datetime | Unset
        if isinstance(_samples_deleted_at, Unset):
            samples_deleted_at = UNSET
        else:
            samples_deleted_at = datetime.datetime.fromisoformat(_samples_deleted_at)

        tracking_session = cls(
            id=id,
            object_=object_,
            shipment_id=shipment_id,
            carrier_id=carrier_id,
            status=status,
            started_at=started_at,
            expires_at=expires_at,
            sample_count=sample_count,
            suspect_count=suspect_count,
            distance_m=distance_m,
            longest_gap_s=longest_gap_s,
            ended_at=ended_at,
            end_reason=end_reason,
            last_sample_at=last_sample_at,
            samples_deleted_at=samples_deleted_at,
        )

        tracking_session.additional_properties = d
        return tracking_session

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
