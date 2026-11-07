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
    from ..models.custodian import Custodian


T = TypeVar("T", bound="DeviceAssignmentType0")


@_attrs_define
class DeviceAssignmentType0:
    id: str | Unset = UNSET
    consignment_id: None | str | Unset = UNSET
    lot_id: None | str | Unset = UNSET
    shipment_id: None | str | Unset = UNSET
    container_number: None | str | Unset = UNSET
    profile_id: None | str | Unset = UNSET
    assigned_at: datetime.datetime | Unset = UNSET
    custodian: Custodian | Unset = UNSET
    """ Who holds the goods (the custodian of record): a Tubebe organisation, or a name and a role. A custodian of
    record is who held the goods at that moment, never a finding of fault. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        consignment_id: None | str | Unset
        if isinstance(self.consignment_id, Unset):
            consignment_id = UNSET
        else:
            consignment_id = self.consignment_id

        lot_id: None | str | Unset
        if isinstance(self.lot_id, Unset):
            lot_id = UNSET
        else:
            lot_id = self.lot_id

        shipment_id: None | str | Unset
        if isinstance(self.shipment_id, Unset):
            shipment_id = UNSET
        else:
            shipment_id = self.shipment_id

        container_number: None | str | Unset
        if isinstance(self.container_number, Unset):
            container_number = UNSET
        else:
            container_number = self.container_number

        profile_id: None | str | Unset
        if isinstance(self.profile_id, Unset):
            profile_id = UNSET
        else:
            profile_id = self.profile_id

        assigned_at: str | Unset = UNSET
        if not isinstance(self.assigned_at, Unset):
            assigned_at = self.assigned_at.isoformat()

        custodian: dict[str, Any] | Unset = UNSET
        if not isinstance(self.custodian, Unset):
            custodian = self.custodian.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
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
        if assigned_at is not UNSET:
            field_dict["assigned_at"] = assigned_at
        if custodian is not UNSET:
            field_dict["custodian"] = custodian

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.custodian import Custodian

        d = dict(src_dict)
        id = d.pop("id", UNSET)

        def _parse_consignment_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        consignment_id = _parse_consignment_id(d.pop("consignment_id", UNSET))

        def _parse_lot_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        lot_id = _parse_lot_id(d.pop("lot_id", UNSET))

        def _parse_shipment_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        shipment_id = _parse_shipment_id(d.pop("shipment_id", UNSET))

        def _parse_container_number(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        container_number = _parse_container_number(d.pop("container_number", UNSET))

        def _parse_profile_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        profile_id = _parse_profile_id(d.pop("profile_id", UNSET))

        _assigned_at = d.pop("assigned_at", UNSET)
        assigned_at: datetime.datetime | Unset
        if isinstance(_assigned_at, Unset):
            assigned_at = UNSET
        else:
            assigned_at = datetime.datetime.fromisoformat(_assigned_at)

        _custodian = d.pop("custodian", UNSET)
        custodian: Custodian | Unset
        if isinstance(_custodian, Unset):
            custodian = UNSET
        else:
            custodian = Custodian.from_dict(_custodian)

        device_assignment_type_0 = cls(
            id=id,
            consignment_id=consignment_id,
            lot_id=lot_id,
            shipment_id=shipment_id,
            container_number=container_number,
            profile_id=profile_id,
            assigned_at=assigned_at,
            custodian=custodian,
        )

        device_assignment_type_0.additional_properties = d
        return device_assignment_type_0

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
