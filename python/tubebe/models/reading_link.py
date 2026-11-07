# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.custodian_input import CustodianInput


T = TypeVar("T", bound="ReadingLink")


@_attrs_define
class ReadingLink:
    """Explicit links that win over the device's assignment."""

    consignment_id: str | Unset = UNSET
    lot_id: str | Unset = UNSET
    shipment_id: str | Unset = UNSET
    container_number: str | Unset = UNSET
    custodian: CustodianInput | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        consignment_id = self.consignment_id

        lot_id = self.lot_id

        shipment_id = self.shipment_id

        container_number = self.container_number

        custodian: dict[str, Any] | Unset = UNSET
        if not isinstance(self.custodian, Unset):
            custodian = self.custodian.to_dict()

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
        if custodian is not UNSET:
            field_dict["custodian"] = custodian

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.custodian_input import CustodianInput

        d = dict(src_dict)
        consignment_id = d.pop("consignment_id", UNSET)

        lot_id = d.pop("lot_id", UNSET)

        shipment_id = d.pop("shipment_id", UNSET)

        container_number = d.pop("container_number", UNSET)

        _custodian = d.pop("custodian", UNSET)
        custodian: CustodianInput | Unset
        if isinstance(_custodian, Unset):
            custodian = UNSET
        else:
            custodian = CustodianInput.from_dict(_custodian)

        reading_link = cls(
            consignment_id=consignment_id,
            lot_id=lot_id,
            shipment_id=shipment_id,
            container_number=container_number,
            custodian=custodian,
        )

        return reading_link
