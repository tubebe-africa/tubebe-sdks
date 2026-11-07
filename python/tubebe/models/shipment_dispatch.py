# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="ShipmentDispatch")


@_attrs_define
class ShipmentDispatch:
    dispatched_at: datetime.datetime | Unset = UNSET
    """ Defaults to now. """
    vehicle_registration: str | Unset = UNSET
    carrier_reference: str | Unset = UNSET
    """ The carrier's waybill or consignment number (G20). """
    estimated_delivery_at: datetime.datetime | Unset = UNSET
    """ A new delivery estimate at handover (replaces the shipment's estimated_delivery_at); not before
    dispatched_at. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        dispatched_at: str | Unset = UNSET
        if not isinstance(self.dispatched_at, Unset):
            dispatched_at = self.dispatched_at.isoformat()

        vehicle_registration = self.vehicle_registration

        carrier_reference = self.carrier_reference

        estimated_delivery_at: str | Unset = UNSET
        if not isinstance(self.estimated_delivery_at, Unset):
            estimated_delivery_at = self.estimated_delivery_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if dispatched_at is not UNSET:
            field_dict["dispatched_at"] = dispatched_at
        if vehicle_registration is not UNSET:
            field_dict["vehicle_registration"] = vehicle_registration
        if carrier_reference is not UNSET:
            field_dict["carrier_reference"] = carrier_reference
        if estimated_delivery_at is not UNSET:
            field_dict["estimated_delivery_at"] = estimated_delivery_at

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        _dispatched_at = d.pop("dispatched_at", UNSET)
        dispatched_at: datetime.datetime | Unset
        if isinstance(_dispatched_at, Unset):
            dispatched_at = UNSET
        else:
            dispatched_at = datetime.datetime.fromisoformat(_dispatched_at)

        vehicle_registration = d.pop("vehicle_registration", UNSET)

        carrier_reference = d.pop("carrier_reference", UNSET)

        _estimated_delivery_at = d.pop("estimated_delivery_at", UNSET)
        estimated_delivery_at: datetime.datetime | Unset
        if isinstance(_estimated_delivery_at, Unset):
            estimated_delivery_at = UNSET
        else:
            estimated_delivery_at = datetime.datetime.fromisoformat(
                _estimated_delivery_at
            )

        shipment_dispatch = cls(
            dispatched_at=dispatched_at,
            vehicle_registration=vehicle_registration,
            carrier_reference=carrier_reference,
            estimated_delivery_at=estimated_delivery_at,
        )

        shipment_dispatch.additional_properties = d
        return shipment_dispatch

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
