# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

T = TypeVar("T", bound="OriginInputGeo")


@_attrs_define
class OriginInputGeo:
    lat: str
    """ A decimal number as a string (never a float). Readings also accept a JSON number. """
    lng: str
    """ A decimal number as a string (never a float). Readings also accept a JSON number. """

    def to_dict(self) -> dict[str, Any]:
        lat = self.lat

        lng = self.lng

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "lat": lat,
                "lng": lng,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        lat = d.pop("lat")

        lng = d.pop("lng")

        origin_input_geo = cls(
            lat=lat,
            lng=lng,
        )

        return origin_input_geo
