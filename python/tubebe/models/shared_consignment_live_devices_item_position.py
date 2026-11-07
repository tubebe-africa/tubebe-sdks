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
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="SharedConsignmentLiveDevicesItemPosition")


@_attrs_define
class SharedConsignmentLiveDevicesItemPosition:
    """Coarse only (0.1 degree, about 11 km), and only when the exporter switched it on for this share."""

    lat: str | Unset = UNSET
    lng: str | Unset = UNSET
    precision: Literal["coarse"] | Unset = UNSET
    measured_at: datetime.datetime | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        lat = self.lat

        lng = self.lng

        precision = self.precision

        measured_at: str | Unset = UNSET
        if not isinstance(self.measured_at, Unset):
            measured_at = self.measured_at.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if lat is not UNSET:
            field_dict["lat"] = lat
        if lng is not UNSET:
            field_dict["lng"] = lng
        if precision is not UNSET:
            field_dict["precision"] = precision
        if measured_at is not UNSET:
            field_dict["measured_at"] = measured_at

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        lat = d.pop("lat", UNSET)

        lng = d.pop("lng", UNSET)

        precision = cast(Literal["coarse"] | Unset, d.pop("precision", UNSET))
        if precision != "coarse" and not isinstance(precision, Unset):
            raise ValueError(f"precision must match const 'coarse', got '{precision}'")

        _measured_at = d.pop("measured_at", UNSET)
        measured_at: datetime.datetime | Unset
        if isinstance(_measured_at, Unset):
            measured_at = UNSET
        else:
            measured_at = datetime.datetime.fromisoformat(_measured_at)

        shared_consignment_live_devices_item_position = cls(
            lat=lat,
            lng=lng,
            precision=precision,
            measured_at=measured_at,
        )

        return shared_consignment_live_devices_item_position
