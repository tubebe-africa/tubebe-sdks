# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.consignment_shipments_item_leg import (
    ConsignmentShipmentsItemLeg,
    check_consignment_shipments_item_leg,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="ConsignmentShipmentsItem")


@_attrs_define
class ConsignmentShipmentsItem:
    shipment_id: str | Unset = UNSET
    leg: ConsignmentShipmentsItemLeg | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        shipment_id = self.shipment_id

        leg: str | Unset = UNSET
        if not isinstance(self.leg, Unset):
            leg = self.leg

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if shipment_id is not UNSET:
            field_dict["shipment_id"] = shipment_id
        if leg is not UNSET:
            field_dict["leg"] = leg

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        shipment_id = d.pop("shipment_id", UNSET)

        _leg = d.pop("leg", UNSET)
        leg: ConsignmentShipmentsItemLeg | Unset
        if isinstance(_leg, Unset):
            leg = UNSET
        else:
            leg = check_consignment_shipments_item_leg(_leg)

        consignment_shipments_item = cls(
            shipment_id=shipment_id,
            leg=leg,
        )

        consignment_shipments_item.additional_properties = d
        return consignment_shipments_item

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
