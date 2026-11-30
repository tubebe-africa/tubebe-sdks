# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.place import Place


T = TypeVar("T", bound="DeliveryPriceInputs")


@_attrs_define
class DeliveryPriceInputs:
    origin: Place
    """ One of the locations you can see (with coordinates), or a coordinate pair of your own. """
    destination: Place
    """ One of the locations you can see (with coordinates), or a coordinate pair of your own. """
    drops: int
    waiting_minutes: int
    pickup_at: datetime.datetime
    weight_kg: None | str | Unset = UNSET
    volume_m3: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        origin = self.origin.to_dict()

        destination = self.destination.to_dict()

        drops = self.drops

        waiting_minutes = self.waiting_minutes

        pickup_at = self.pickup_at.isoformat()

        weight_kg: None | str | Unset
        if isinstance(self.weight_kg, Unset):
            weight_kg = UNSET
        else:
            weight_kg = self.weight_kg

        volume_m3: None | str | Unset
        if isinstance(self.volume_m3, Unset):
            volume_m3 = UNSET
        else:
            volume_m3 = self.volume_m3

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "origin": origin,
                "destination": destination,
                "drops": drops,
                "waiting_minutes": waiting_minutes,
                "pickup_at": pickup_at,
            }
        )
        if weight_kg is not UNSET:
            field_dict["weight_kg"] = weight_kg
        if volume_m3 is not UNSET:
            field_dict["volume_m3"] = volume_m3

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.place import Place

        d = dict(src_dict)
        origin = Place.from_dict(d.pop("origin"))

        destination = Place.from_dict(d.pop("destination"))

        drops = d.pop("drops")

        waiting_minutes = d.pop("waiting_minutes")

        pickup_at = datetime.datetime.fromisoformat(d.pop("pickup_at"))

        def _parse_weight_kg(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        weight_kg = _parse_weight_kg(d.pop("weight_kg", UNSET))

        def _parse_volume_m3(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        volume_m3 = _parse_volume_m3(d.pop("volume_m3", UNSET))

        delivery_price_inputs = cls(
            origin=origin,
            destination=destination,
            drops=drops,
            waiting_minutes=waiting_minutes,
            pickup_at=pickup_at,
            weight_kg=weight_kg,
            volume_m3=volume_m3,
        )

        delivery_price_inputs.additional_properties = d
        return delivery_price_inputs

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
