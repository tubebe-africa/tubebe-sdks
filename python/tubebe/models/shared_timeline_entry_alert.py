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
    from ..models.shared_custodian import SharedCustodian


T = TypeVar("T", bound="SharedTimelineEntryAlert")


@_attrs_define
class SharedTimelineEntryAlert:
    id: str | Unset = UNSET
    kind: str | Unset = UNSET
    status: str | Unset = UNSET
    direction: str | Unset = UNSET
    started_at: datetime.datetime | Unset = UNSET
    ended_at: datetime.datetime | Unset = UNSET
    minutes: int | Unset = UNSET
    peak_celsius: str | Unset = UNSET
    device_id: str | Unset = UNSET
    custodian_of_record: SharedCustodian | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        kind = self.kind

        status = self.status

        direction = self.direction

        started_at: str | Unset = UNSET
        if not isinstance(self.started_at, Unset):
            started_at = self.started_at.isoformat()

        ended_at: str | Unset = UNSET
        if not isinstance(self.ended_at, Unset):
            ended_at = self.ended_at.isoformat()

        minutes = self.minutes

        peak_celsius = self.peak_celsius

        device_id = self.device_id

        custodian_of_record: dict[str, Any] | Unset = UNSET
        if not isinstance(self.custodian_of_record, Unset):
            custodian_of_record = self.custodian_of_record.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if kind is not UNSET:
            field_dict["kind"] = kind
        if status is not UNSET:
            field_dict["status"] = status
        if direction is not UNSET:
            field_dict["direction"] = direction
        if started_at is not UNSET:
            field_dict["started_at"] = started_at
        if ended_at is not UNSET:
            field_dict["ended_at"] = ended_at
        if minutes is not UNSET:
            field_dict["minutes"] = minutes
        if peak_celsius is not UNSET:
            field_dict["peak_celsius"] = peak_celsius
        if device_id is not UNSET:
            field_dict["device_id"] = device_id
        if custodian_of_record is not UNSET:
            field_dict["custodian_of_record"] = custodian_of_record

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.shared_custodian import SharedCustodian

        d = dict(src_dict)
        id = d.pop("id", UNSET)

        kind = d.pop("kind", UNSET)

        status = d.pop("status", UNSET)

        direction = d.pop("direction", UNSET)

        _started_at = d.pop("started_at", UNSET)
        started_at: datetime.datetime | Unset
        if isinstance(_started_at, Unset):
            started_at = UNSET
        else:
            started_at = datetime.datetime.fromisoformat(_started_at)

        _ended_at = d.pop("ended_at", UNSET)
        ended_at: datetime.datetime | Unset
        if isinstance(_ended_at, Unset):
            ended_at = UNSET
        else:
            ended_at = datetime.datetime.fromisoformat(_ended_at)

        minutes = d.pop("minutes", UNSET)

        peak_celsius = d.pop("peak_celsius", UNSET)

        device_id = d.pop("device_id", UNSET)

        _custodian_of_record = d.pop("custodian_of_record", UNSET)
        custodian_of_record: SharedCustodian | Unset
        if isinstance(_custodian_of_record, Unset):
            custodian_of_record = UNSET
        else:
            custodian_of_record = SharedCustodian.from_dict(_custodian_of_record)

        shared_timeline_entry_alert = cls(
            id=id,
            kind=kind,
            status=status,
            direction=direction,
            started_at=started_at,
            ended_at=ended_at,
            minutes=minutes,
            peak_celsius=peak_celsius,
            device_id=device_id,
            custodian_of_record=custodian_of_record,
        )

        return shared_timeline_entry_alert
