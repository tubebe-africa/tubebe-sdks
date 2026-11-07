# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.consignment_shipment_add_leg import (
    ConsignmentShipmentAddLeg,
    check_consignment_shipment_add_leg,
)

T = TypeVar("T", bound="ConsignmentShipmentAdd")


@_attrs_define
class ConsignmentShipmentAdd:
    shipment_id: str
    leg: ConsignmentShipmentAddLeg

    def to_dict(self) -> dict[str, Any]:
        shipment_id = self.shipment_id

        leg: str = self.leg

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "shipment_id": shipment_id,
                "leg": leg,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        shipment_id = d.pop("shipment_id")

        leg = check_consignment_shipment_add_leg(d.pop("leg"))

        consignment_shipment_add = cls(
            shipment_id=shipment_id,
            leg=leg,
        )

        return consignment_shipment_add
