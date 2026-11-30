# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="Place")


@_attrs_define
class Place:
    """One of the locations you can see (with coordinates), or a coordinate pair of your own."""

    location_id: str | Unset = UNSET
    lat: float | Unset = UNSET
    lng: float | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        location_id = self.location_id

        lat = self.lat

        lng = self.lng

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if location_id is not UNSET:
            field_dict["location_id"] = location_id
        if lat is not UNSET:
            field_dict["lat"] = lat
        if lng is not UNSET:
            field_dict["lng"] = lng

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        location_id = d.pop("location_id", UNSET)

        lat = d.pop("lat", UNSET)

        lng = d.pop("lng", UNSET)

        place = cls(
            location_id=location_id,
            lat=lat,
            lng=lng,
        )

        return place
