# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="ReadingPosition")


@_attrs_define
class ReadingPosition:
    """A GPS fix. It can identify a driver (C3), so it is kept 90 days and never shown to a buyer unless the exporter
    switches coarse position on for a share.

    """

    lat: float | str
    """ A decimal number, as a string (preferred) or a JSON number (loggers often send numbers). """
    lng: float | str
    """ A decimal number, as a string (preferred) or a JSON number (loggers often send numbers). """
    accuracy_m: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        lat: float | str
        lat = self.lat

        lng: float | str
        lng = self.lng

        accuracy_m = self.accuracy_m

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "lat": lat,
                "lng": lng,
            }
        )
        if accuracy_m is not UNSET:
            field_dict["accuracy_m"] = accuracy_m

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)

        def _parse_lat(data: object) -> float | str:
            return cast(float | str, data)

        lat = _parse_lat(d.pop("lat"))

        def _parse_lng(data: object) -> float | str:
            return cast(float | str, data)

        lng = _parse_lng(d.pop("lng"))

        accuracy_m = d.pop("accuracy_m", UNSET)

        reading_position = cls(
            lat=lat,
            lng=lng,
            accuracy_m=accuracy_m,
        )

        return reading_position
