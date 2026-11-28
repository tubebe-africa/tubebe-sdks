# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

T = TypeVar("T", bound="TrackingPosition")


@_attrs_define
class TrackingPosition:
    """The driver's latest plausible position, shown only as the visibility policy allows. A driver's position is sensitive
    personal data.

    """

    lat: float
    """ Sensitive personal data: never store, log or forward it. """
    lng: float
    """ Sensitive personal data: never store, log or forward it. """
    accuracy_m: int
    sampled_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        lat = self.lat

        lng = self.lng

        accuracy_m = self.accuracy_m

        sampled_at = self.sampled_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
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

        tracking_position = cls(
            lat=lat,
            lng=lng,
            accuracy_m=accuracy_m,
            sampled_at=sampled_at,
        )

        tracking_position.additional_properties = d
        return tracking_position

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
