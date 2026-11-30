# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.vehicle_type import VehicleType, check_vehicle_type
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.place import Place


T = TypeVar("T", bound="DeliveryPriceCalculationCreate")


@_attrs_define
class DeliveryPriceCalculationCreate:
    """Name the card (rate_card_id) or the vehicle type (your active card for it), not both."""

    origin: Place
    """ One of the locations you can see (with coordinates), or a coordinate pair of your own. """
    destination: Place
    """ One of the locations you can see (with coordinates), or a coordinate pair of your own. """
    rate_card_id: str | Unset = UNSET
    vehicle_type: VehicleType | Unset = UNSET
    """ The vehicle a rate card is for. Clients must tolerate new values. """
    weight_kg: str | Unset = UNSET
    """ Required when the card prices weight. """
    volume_m3: str | Unset = UNSET
    """ Required when the card prices volume. """
    drops: int | Unset = 1
    waiting_minutes: int | Unset = 0
    pickup_at: datetime.datetime | Unset = UNSET
    """ For the night and weekend rules and the fuel adjustment's date; default now. """

    def to_dict(self) -> dict[str, Any]:
        origin = self.origin.to_dict()

        destination = self.destination.to_dict()

        rate_card_id = self.rate_card_id

        vehicle_type: str | Unset = UNSET
        if not isinstance(self.vehicle_type, Unset):
            vehicle_type = self.vehicle_type

        weight_kg = self.weight_kg

        volume_m3 = self.volume_m3

        drops = self.drops

        waiting_minutes = self.waiting_minutes

        pickup_at: str | Unset = UNSET
        if not isinstance(self.pickup_at, Unset):
            pickup_at = self.pickup_at.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "origin": origin,
                "destination": destination,
            }
        )
        if rate_card_id is not UNSET:
            field_dict["rate_card_id"] = rate_card_id
        if vehicle_type is not UNSET:
            field_dict["vehicle_type"] = vehicle_type
        if weight_kg is not UNSET:
            field_dict["weight_kg"] = weight_kg
        if volume_m3 is not UNSET:
            field_dict["volume_m3"] = volume_m3
        if drops is not UNSET:
            field_dict["drops"] = drops
        if waiting_minutes is not UNSET:
            field_dict["waiting_minutes"] = waiting_minutes
        if pickup_at is not UNSET:
            field_dict["pickup_at"] = pickup_at

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.place import Place

        d = dict(src_dict)
        origin = Place.from_dict(d.pop("origin"))

        destination = Place.from_dict(d.pop("destination"))

        rate_card_id = d.pop("rate_card_id", UNSET)

        _vehicle_type = d.pop("vehicle_type", UNSET)
        vehicle_type: VehicleType | Unset
        if isinstance(_vehicle_type, Unset):
            vehicle_type = UNSET
        else:
            vehicle_type = check_vehicle_type(_vehicle_type)

        weight_kg = d.pop("weight_kg", UNSET)

        volume_m3 = d.pop("volume_m3", UNSET)

        drops = d.pop("drops", UNSET)

        waiting_minutes = d.pop("waiting_minutes", UNSET)

        _pickup_at = d.pop("pickup_at", UNSET)
        pickup_at: datetime.datetime | Unset
        if isinstance(_pickup_at, Unset):
            pickup_at = UNSET
        else:
            pickup_at = datetime.datetime.fromisoformat(_pickup_at)

        delivery_price_calculation_create = cls(
            origin=origin,
            destination=destination,
            rate_card_id=rate_card_id,
            vehicle_type=vehicle_type,
            weight_kg=weight_kg,
            volume_m3=volume_m3,
            drops=drops,
            waiting_minutes=waiting_minutes,
            pickup_at=pickup_at,
        )

        return delivery_price_calculation_create
