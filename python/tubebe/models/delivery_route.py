# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.delivery_route_distance_basis import (
    DeliveryRouteDistanceBasis,
    check_delivery_route_distance_basis,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="DeliveryRoute")


@_attrs_define
class DeliveryRoute:
    distance_m: int
    distance_km: str
    duration_s: int
    """ Estimated driving time in seconds. """
    distance_basis: DeliveryRouteDistanceBasis
    """ road: the fastest driving route of the routing service. straight_line: the great-circle distance times 1.3,
    at 25 km/h (the default, and the fallback when the routing service is not available). """
    fallback_reason: None | str | Unset = UNSET
    """ Set when road routing failed and the straight-line estimate was used instead. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        distance_m = self.distance_m

        distance_km = self.distance_km

        duration_s = self.duration_s

        distance_basis: str = self.distance_basis

        fallback_reason: None | str | Unset
        if isinstance(self.fallback_reason, Unset):
            fallback_reason = UNSET
        else:
            fallback_reason = self.fallback_reason

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "distance_m": distance_m,
                "distance_km": distance_km,
                "duration_s": duration_s,
                "distance_basis": distance_basis,
            }
        )
        if fallback_reason is not UNSET:
            field_dict["fallback_reason"] = fallback_reason

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        distance_m = d.pop("distance_m")

        distance_km = d.pop("distance_km")

        duration_s = d.pop("duration_s")

        distance_basis = check_delivery_route_distance_basis(d.pop("distance_basis"))

        def _parse_fallback_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        fallback_reason = _parse_fallback_reason(d.pop("fallback_reason", UNSET))

        delivery_route = cls(
            distance_m=distance_m,
            distance_km=distance_km,
            duration_s=duration_s,
            distance_basis=distance_basis,
            fallback_reason=fallback_reason,
        )

        delivery_route.additional_properties = d
        return delivery_route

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
