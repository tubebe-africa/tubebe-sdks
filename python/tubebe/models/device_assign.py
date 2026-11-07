# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.custodian_input import CustodianInput


T = TypeVar("T", bound="DeviceAssign")


@_attrs_define
class DeviceAssign:
    """At least one of consignment_id, lot_id, shipment_id or container_number. Readings from `at` attach there."""

    consignment_id: str | Unset = UNSET
    lot_id: str | Unset = UNSET
    shipment_id: str | Unset = UNSET
    container_number: str | Unset = UNSET
    profile_id: str | Unset = UNSET
    custodian: CustodianInput | Unset = UNSET
    at: datetime.datetime | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        consignment_id = self.consignment_id

        lot_id = self.lot_id

        shipment_id = self.shipment_id

        container_number = self.container_number

        profile_id = self.profile_id

        custodian: dict[str, Any] | Unset = UNSET
        if not isinstance(self.custodian, Unset):
            custodian = self.custodian.to_dict()

        at: str | Unset = UNSET
        if not isinstance(self.at, Unset):
            at = self.at.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if consignment_id is not UNSET:
            field_dict["consignment_id"] = consignment_id
        if lot_id is not UNSET:
            field_dict["lot_id"] = lot_id
        if shipment_id is not UNSET:
            field_dict["shipment_id"] = shipment_id
        if container_number is not UNSET:
            field_dict["container_number"] = container_number
        if profile_id is not UNSET:
            field_dict["profile_id"] = profile_id
        if custodian is not UNSET:
            field_dict["custodian"] = custodian
        if at is not UNSET:
            field_dict["at"] = at

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.custodian_input import CustodianInput

        d = dict(src_dict)
        consignment_id = d.pop("consignment_id", UNSET)

        lot_id = d.pop("lot_id", UNSET)

        shipment_id = d.pop("shipment_id", UNSET)

        container_number = d.pop("container_number", UNSET)

        profile_id = d.pop("profile_id", UNSET)

        _custodian = d.pop("custodian", UNSET)
        custodian: CustodianInput | Unset
        if isinstance(_custodian, Unset):
            custodian = UNSET
        else:
            custodian = CustodianInput.from_dict(_custodian)

        _at = d.pop("at", UNSET)
        at: datetime.datetime | Unset
        if isinstance(_at, Unset):
            at = UNSET
        else:
            at = datetime.datetime.fromisoformat(_at)

        device_assign = cls(
            consignment_id=consignment_id,
            lot_id=lot_id,
            shipment_id=shipment_id,
            container_number=container_number,
            profile_id=profile_id,
            custodian=custodian,
            at=at,
        )

        return device_assign
