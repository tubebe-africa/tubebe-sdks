# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

T = TypeVar("T", bound="LocationSampleInput")


@_attrs_define
class LocationSampleInput:
    """One GPS fix. A driver's position is handled as sensitive personal data."""

    lat: float
    """ Latitude (WGS 84). Sensitive personal data: sealed at rest, never logged. """
    lng: float
    """ Longitude (WGS 84). Sensitive personal data: sealed at rest, never logged. """
    accuracy_m: int
    """ The fix's accuracy radius in metres; above 1,000 the sample is rejected (accuracy_too_low). """
    sampled_at: datetime.datetime
    """ When the device took the fix. """

    def to_dict(self) -> dict[str, Any]:
        lat = self.lat

        lng = self.lng

        accuracy_m = self.accuracy_m

        sampled_at = self.sampled_at.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "lat": lat,
                "lng": lng,
                "accuracy_m": accuracy_m,
                "sampled_at": sampled_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        lat = d.pop("lat")

        lng = d.pop("lng")

        accuracy_m = d.pop("accuracy_m")

        sampled_at = datetime.datetime.fromisoformat(d.pop("sampled_at"))

        location_sample_input = cls(
            lat=lat,
            lng=lng,
            accuracy_m=accuracy_m,
            sampled_at=sampled_at,
        )

        return location_sample_input
