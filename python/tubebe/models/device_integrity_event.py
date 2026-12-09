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

from ..models.device_integrity_event_kind import (
    DeviceIntegrityEventKind,
    check_device_integrity_event_kind,
)
from ..models.device_integrity_event_status import (
    DeviceIntegrityEventStatus,
    check_device_integrity_event_status,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.device_integrity_event_detail import DeviceIntegrityEventDetail


T = TypeVar("T", bound="DeviceIntegrityEvent")


@_attrs_define
class DeviceIntegrityEvent:
    id: str
    object_: Literal["device_integrity_event"]
    device_id: str
    kind: DeviceIntegrityEventKind
    status: DeviceIntegrityEventStatus
    detail: DeviceIntegrityEventDetail
    """ By kind: the sequences and instants around a gap or reset, the signing key and reason of a refusal, the
    calibration due date. """
    occurrences: int
    first_seen_at: datetime.datetime
    last_seen_at: datetime.datetime
    resolved_at: datetime.datetime | None | Unset = UNSET
    batch_id: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        object_ = self.object_

        device_id = self.device_id

        kind: str = self.kind

        status: str = self.status

        detail = self.detail.to_dict()

        occurrences = self.occurrences

        first_seen_at = self.first_seen_at.isoformat()

        last_seen_at = self.last_seen_at.isoformat()

        resolved_at: None | str | Unset
        if isinstance(self.resolved_at, Unset):
            resolved_at = UNSET
        elif isinstance(self.resolved_at, datetime.datetime):
            resolved_at = self.resolved_at.isoformat()
        else:
            resolved_at = self.resolved_at

        batch_id: None | str | Unset
        if isinstance(self.batch_id, Unset):
            batch_id = UNSET
        else:
            batch_id = self.batch_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "object": object_,
                "device_id": device_id,
                "kind": kind,
                "status": status,
                "detail": detail,
                "occurrences": occurrences,
                "first_seen_at": first_seen_at,
                "last_seen_at": last_seen_at,
            }
        )
        if resolved_at is not UNSET:
            field_dict["resolved_at"] = resolved_at
        if batch_id is not UNSET:
            field_dict["batch_id"] = batch_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.device_integrity_event_detail import (
            DeviceIntegrityEventDetail,
        )

        d = dict(src_dict)
        id = d.pop("id")

        object_ = cast(Literal["device_integrity_event"], d.pop("object"))
        if object_ != "device_integrity_event":
            raise ValueError(
                f"object must match const 'device_integrity_event', got '{object_}'"
            )

        device_id = d.pop("device_id")

        kind = check_device_integrity_event_kind(d.pop("kind"))

        status = check_device_integrity_event_status(d.pop("status"))

        detail = DeviceIntegrityEventDetail.from_dict(d.pop("detail"))

        occurrences = d.pop("occurrences")

        first_seen_at = datetime.datetime.fromisoformat(d.pop("first_seen_at"))

        last_seen_at = datetime.datetime.fromisoformat(d.pop("last_seen_at"))

        def _parse_resolved_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_nullable_timestamp_type_0 = (
                    datetime.datetime.fromisoformat(data)
                )

                return componentsschemas_nullable_timestamp_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        resolved_at = _parse_resolved_at(d.pop("resolved_at", UNSET))

        def _parse_batch_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        batch_id = _parse_batch_id(d.pop("batch_id", UNSET))

        device_integrity_event = cls(
            id=id,
            object_=object_,
            device_id=device_id,
            kind=kind,
            status=status,
            detail=detail,
            occurrences=occurrences,
            first_seen_at=first_seen_at,
            last_seen_at=last_seen_at,
            resolved_at=resolved_at,
            batch_id=batch_id,
        )

        device_integrity_event.additional_properties = d
        return device_integrity_event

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
