# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.reading import Reading


T = TypeVar("T", bound="DeviceReadingsType0")


@_attrs_define
class DeviceReadingsType0:
    readings: list[Reading]
    device_id: str | Unset = UNSET
    serial: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        readings = []
        for readings_item_data in self.readings:
            readings_item = readings_item_data.to_dict()
            readings.append(readings_item)

        device_id = self.device_id

        serial = self.serial

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "readings": readings,
            }
        )
        if device_id is not UNSET:
            field_dict["device_id"] = device_id
        if serial is not UNSET:
            field_dict["serial"] = serial

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.reading import Reading

        d = dict(src_dict)
        readings = []
        _readings = d.pop("readings")
        for readings_item_data in _readings:
            readings_item = Reading.from_dict(readings_item_data)

            readings.append(readings_item)

        device_id = d.pop("device_id", UNSET)

        serial = d.pop("serial", UNSET)

        device_readings_type_0 = cls(
            readings=readings,
            device_id=device_id,
            serial=serial,
        )

        return device_readings_type_0
