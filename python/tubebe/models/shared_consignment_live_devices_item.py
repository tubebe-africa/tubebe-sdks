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
    from ..models.shared_consignment_live_devices_item_position import (
        SharedConsignmentLiveDevicesItemPosition,
    )


T = TypeVar("T", bound="SharedConsignmentLiveDevicesItem")


@_attrs_define
class SharedConsignmentLiveDevicesItem:
    device_id: str | Unset = UNSET
    kind: str | Unset = UNSET
    last_measured_at: datetime.datetime | Unset = UNSET
    last_received_at: datetime.datetime | Unset = UNSET
    temperature_celsius: str | Unset = UNSET
    silent: bool | Unset = UNSET
    position: SharedConsignmentLiveDevicesItemPosition | Unset = UNSET
    """ Coarse only (0.1 degree, about 11 km), and only when the exporter switched it on for this share. """

    def to_dict(self) -> dict[str, Any]:
        device_id = self.device_id

        kind = self.kind

        last_measured_at: str | Unset = UNSET
        if not isinstance(self.last_measured_at, Unset):
            last_measured_at = self.last_measured_at.isoformat()

        last_received_at: str | Unset = UNSET
        if not isinstance(self.last_received_at, Unset):
            last_received_at = self.last_received_at.isoformat()

        temperature_celsius = self.temperature_celsius

        silent = self.silent

        position: dict[str, Any] | Unset = UNSET
        if not isinstance(self.position, Unset):
            position = self.position.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if device_id is not UNSET:
            field_dict["device_id"] = device_id
        if kind is not UNSET:
            field_dict["kind"] = kind
        if last_measured_at is not UNSET:
            field_dict["last_measured_at"] = last_measured_at
        if last_received_at is not UNSET:
            field_dict["last_received_at"] = last_received_at
        if temperature_celsius is not UNSET:
            field_dict["temperature_celsius"] = temperature_celsius
        if silent is not UNSET:
            field_dict["silent"] = silent
        if position is not UNSET:
            field_dict["position"] = position

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.shared_consignment_live_devices_item_position import (
            SharedConsignmentLiveDevicesItemPosition,
        )

        d = dict(src_dict)
        device_id = d.pop("device_id", UNSET)

        kind = d.pop("kind", UNSET)

        _last_measured_at = d.pop("last_measured_at", UNSET)
        last_measured_at: datetime.datetime | Unset
        if isinstance(_last_measured_at, Unset):
            last_measured_at = UNSET
        else:
            last_measured_at = datetime.datetime.fromisoformat(_last_measured_at)

        _last_received_at = d.pop("last_received_at", UNSET)
        last_received_at: datetime.datetime | Unset
        if isinstance(_last_received_at, Unset):
            last_received_at = UNSET
        else:
            last_received_at = datetime.datetime.fromisoformat(_last_received_at)

        temperature_celsius = d.pop("temperature_celsius", UNSET)

        silent = d.pop("silent", UNSET)

        _position = d.pop("position", UNSET)
        position: SharedConsignmentLiveDevicesItemPosition | Unset
        if isinstance(_position, Unset):
            position = UNSET
        else:
            position = SharedConsignmentLiveDevicesItemPosition.from_dict(_position)

        shared_consignment_live_devices_item = cls(
            device_id=device_id,
            kind=kind,
            last_measured_at=last_measured_at,
            last_received_at=last_received_at,
            temperature_celsius=temperature_celsius,
            silent=silent,
            position=position,
        )

        return shared_consignment_live_devices_item
