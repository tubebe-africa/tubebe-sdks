# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import (
    TYPE_CHECKING,
    Any,
    Literal,
    TypeVar,
    cast,
)

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.vehicle_type import VehicleType, check_vehicle_type

if TYPE_CHECKING:
    from ..models.delivery_price_inputs import DeliveryPriceInputs
    from ..models.delivery_price_line import DeliveryPriceLine
    from ..models.delivery_price_vat import DeliveryPriceVAT
    from ..models.delivery_route import DeliveryRoute
    from ..models.money import Money


T = TypeVar("T", bound="DeliveryPriceCalculation")


@_attrs_define
class DeliveryPriceCalculation:
    """Your price for one delivery from your own rate card, recorded for your own audit (who, when, the inputs, the card
    version and the result). Only your organisation can read it.

    """

    id: str
    object_: Literal["delivery_price_calculation"]
    organization_id: str
    rate_card_id: str
    rate_card_version: int
    rate_card_version_id: str
    vehicle_type: VehicleType
    """ The vehicle a rate card is for. Clients must tolerate new values. """
    inputs: DeliveryPriceInputs
    route: DeliveryRoute
    lines: list[DeliveryPriceLine]
    """ In the pricing order; see the calculator guide. """
    subtotal: Money
    """ A monetary amount. `amount` is a decimal string, never a float. """
    vat: DeliveryPriceVAT
    total: Money
    """ A monetary amount. `amount` is a decimal string, never a float. """
    calculated_by: str
    """ The membership of the person who calculated, or client:<id> for a machine client. """
    created_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        object_ = self.object_

        organization_id = self.organization_id

        rate_card_id = self.rate_card_id

        rate_card_version = self.rate_card_version

        rate_card_version_id = self.rate_card_version_id

        vehicle_type: str = self.vehicle_type

        inputs = self.inputs.to_dict()

        route = self.route.to_dict()

        lines = []
        for lines_item_data in self.lines:
            lines_item = lines_item_data.to_dict()
            lines.append(lines_item)

        subtotal = self.subtotal.to_dict()

        vat = self.vat.to_dict()

        total = self.total.to_dict()

        calculated_by = self.calculated_by

        created_at = self.created_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "object": object_,
                "organization_id": organization_id,
                "rate_card_id": rate_card_id,
                "rate_card_version": rate_card_version,
                "rate_card_version_id": rate_card_version_id,
                "vehicle_type": vehicle_type,
                "inputs": inputs,
                "route": route,
                "lines": lines,
                "subtotal": subtotal,
                "vat": vat,
                "total": total,
                "calculated_by": calculated_by,
                "created_at": created_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.delivery_price_inputs import DeliveryPriceInputs
        from ..models.delivery_price_line import DeliveryPriceLine
        from ..models.delivery_price_vat import DeliveryPriceVAT
        from ..models.delivery_route import DeliveryRoute
        from ..models.money import Money

        d = dict(src_dict)
        id = d.pop("id")

        object_ = cast(Literal["delivery_price_calculation"], d.pop("object"))
        if object_ != "delivery_price_calculation":
            raise ValueError(
                f"object must match const 'delivery_price_calculation', got '{object_}'"
            )

        organization_id = d.pop("organization_id")

        rate_card_id = d.pop("rate_card_id")

        rate_card_version = d.pop("rate_card_version")

        rate_card_version_id = d.pop("rate_card_version_id")

        vehicle_type = check_vehicle_type(d.pop("vehicle_type"))

        inputs = DeliveryPriceInputs.from_dict(d.pop("inputs"))

        route = DeliveryRoute.from_dict(d.pop("route"))

        lines = []
        _lines = d.pop("lines")
        for lines_item_data in _lines:
            lines_item = DeliveryPriceLine.from_dict(lines_item_data)

            lines.append(lines_item)

        subtotal = Money.from_dict(d.pop("subtotal"))

        vat = DeliveryPriceVAT.from_dict(d.pop("vat"))

        total = Money.from_dict(d.pop("total"))

        calculated_by = d.pop("calculated_by")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        delivery_price_calculation = cls(
            id=id,
            object_=object_,
            organization_id=organization_id,
            rate_card_id=rate_card_id,
            rate_card_version=rate_card_version,
            rate_card_version_id=rate_card_version_id,
            vehicle_type=vehicle_type,
            inputs=inputs,
            route=route,
            lines=lines,
            subtotal=subtotal,
            vat=vat,
            total=total,
            calculated_by=calculated_by,
            created_at=created_at,
        )

        delivery_price_calculation.additional_properties = d
        return delivery_price_calculation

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
