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
    from ..models.custom_fields import CustomFields
    from ..models.metadata import Metadata
    from ..models.shipment_create_handling_units_item import (
        ShipmentCreateHandlingUnitsItem,
    )
    from ..models.shipment_create_lines_item import ShipmentCreateLinesItem


T = TypeVar("T", bound="ShipmentCreate")


@_attrs_define
class ShipmentCreate:
    order_ids: list[str]
    origin_location_id: str
    destination_location_id: str
    carrier_id: str | Unset = UNSET
    sscc: str | Unset = UNSET
    vehicle_registration: str | Unset = UNSET
    driver_phone: str | Unset = UNSET
    planned_dispatch_at: datetime.datetime | Unset = UNSET
    estimated_delivery_at: datetime.datetime | Unset = UNSET
    """ When you expect the goods to arrive; not before planned_dispatch_at. """
    number: str | Unset = UNSET
    """ Your despatch advice number; unique among your shipments. """
    carrier_reference: str | Unset = UNSET
    lines: list[ShipmentCreateLinesItem] | Unset = UNSET
    """ Despatch lines. The total per order line may not exceed what is still open on the order once its other open
    shipments are counted: accepted − delivered − cancelled − the despatch lines of its shipments booked,
    dispatched, in transit or in exception (exceeds_open_quantity, CI-31); once declared, deliveries receive at most
    what was shipped. Dispatching a shipment with despatch lines from one of your outlets fulfils the reservations
    that follow those order lines there (DS-285). Optional, except that a shipment carrying an open line of a health
    product must declare its lines (lines required_for_health_products), and each health product line carries a GS1
    batch and an expiry date. A batch under an active recall is refused (batch_recalled) unless the consignee is the
    brand owner that recalled it; a batch the order line names must be the one shipped. """
    handling_units: list[ShipmentCreateHandlingUnitsItem] | Unset = UNSET
    custom_fields: CustomFields | Unset = UNSET
    """ Namespaced custom fields (`<namespace>.<field>`), typed and validated against the organisation's
    definitions. """
    metadata: Metadata | Unset = UNSET
    """ Up to 50 caller-defined string pairs for your own references. Never interpreted by Tubebe. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        order_ids = self.order_ids

        origin_location_id = self.origin_location_id

        destination_location_id = self.destination_location_id

        carrier_id = self.carrier_id

        sscc = self.sscc

        vehicle_registration = self.vehicle_registration

        driver_phone = self.driver_phone

        planned_dispatch_at: str | Unset = UNSET
        if not isinstance(self.planned_dispatch_at, Unset):
            planned_dispatch_at = self.planned_dispatch_at.isoformat()

        estimated_delivery_at: str | Unset = UNSET
        if not isinstance(self.estimated_delivery_at, Unset):
            estimated_delivery_at = self.estimated_delivery_at.isoformat()

        number = self.number

        carrier_reference = self.carrier_reference

        lines: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.lines, Unset):
            lines = []
            for lines_item_data in self.lines:
                lines_item = lines_item_data.to_dict()
                lines.append(lines_item)

        handling_units: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.handling_units, Unset):
            handling_units = []
            for handling_units_item_data in self.handling_units:
                handling_units_item = handling_units_item_data.to_dict()
                handling_units.append(handling_units_item)

        custom_fields: dict[str, Any] | Unset = UNSET
        if not isinstance(self.custom_fields, Unset):
            custom_fields = self.custom_fields.to_dict()

        metadata: dict[str, Any] | Unset = UNSET
        if not isinstance(self.metadata, Unset):
            metadata = self.metadata.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "order_ids": order_ids,
                "origin_location_id": origin_location_id,
                "destination_location_id": destination_location_id,
            }
        )
        if carrier_id is not UNSET:
            field_dict["carrier_id"] = carrier_id
        if sscc is not UNSET:
            field_dict["sscc"] = sscc
        if vehicle_registration is not UNSET:
            field_dict["vehicle_registration"] = vehicle_registration
        if driver_phone is not UNSET:
            field_dict["driver_phone"] = driver_phone
        if planned_dispatch_at is not UNSET:
            field_dict["planned_dispatch_at"] = planned_dispatch_at
        if estimated_delivery_at is not UNSET:
            field_dict["estimated_delivery_at"] = estimated_delivery_at
        if number is not UNSET:
            field_dict["number"] = number
        if carrier_reference is not UNSET:
            field_dict["carrier_reference"] = carrier_reference
        if lines is not UNSET:
            field_dict["lines"] = lines
        if handling_units is not UNSET:
            field_dict["handling_units"] = handling_units
        if custom_fields is not UNSET:
            field_dict["custom_fields"] = custom_fields
        if metadata is not UNSET:
            field_dict["metadata"] = metadata

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.custom_fields import CustomFields
        from ..models.metadata import Metadata
        from ..models.shipment_create_handling_units_item import (
            ShipmentCreateHandlingUnitsItem,
        )
        from ..models.shipment_create_lines_item import (
            ShipmentCreateLinesItem,
        )

        d = dict(src_dict)
        order_ids = cast(list[str], d.pop("order_ids"))

        origin_location_id = d.pop("origin_location_id")

        destination_location_id = d.pop("destination_location_id")

        carrier_id = d.pop("carrier_id", UNSET)

        sscc = d.pop("sscc", UNSET)

        vehicle_registration = d.pop("vehicle_registration", UNSET)

        driver_phone = d.pop("driver_phone", UNSET)

        _planned_dispatch_at = d.pop("planned_dispatch_at", UNSET)
        planned_dispatch_at: datetime.datetime | Unset
        if isinstance(_planned_dispatch_at, Unset):
            planned_dispatch_at = UNSET
        else:
            planned_dispatch_at = datetime.datetime.fromisoformat(_planned_dispatch_at)

        _estimated_delivery_at = d.pop("estimated_delivery_at", UNSET)
        estimated_delivery_at: datetime.datetime | Unset
        if isinstance(_estimated_delivery_at, Unset):
            estimated_delivery_at = UNSET
        else:
            estimated_delivery_at = datetime.datetime.fromisoformat(
                _estimated_delivery_at
            )

        number = d.pop("number", UNSET)

        carrier_reference = d.pop("carrier_reference", UNSET)

        _lines = d.pop("lines", UNSET)
        lines: list[ShipmentCreateLinesItem] | Unset = UNSET
        if _lines is not UNSET:
            lines = []
            for lines_item_data in _lines:
                lines_item = ShipmentCreateLinesItem.from_dict(lines_item_data)

                lines.append(lines_item)

        _handling_units = d.pop("handling_units", UNSET)
        handling_units: list[ShipmentCreateHandlingUnitsItem] | Unset = UNSET
        if _handling_units is not UNSET:
            handling_units = []
            for handling_units_item_data in _handling_units:
                handling_units_item = ShipmentCreateHandlingUnitsItem.from_dict(
                    handling_units_item_data
                )

                handling_units.append(handling_units_item)

        _custom_fields = d.pop("custom_fields", UNSET)
        custom_fields: CustomFields | Unset
        if isinstance(_custom_fields, Unset):
            custom_fields = UNSET
        else:
            custom_fields = CustomFields.from_dict(_custom_fields)

        _metadata = d.pop("metadata", UNSET)
        metadata: Metadata | Unset
        if isinstance(_metadata, Unset):
            metadata = UNSET
        else:
            metadata = Metadata.from_dict(_metadata)

        shipment_create = cls(
            order_ids=order_ids,
            origin_location_id=origin_location_id,
            destination_location_id=destination_location_id,
            carrier_id=carrier_id,
            sscc=sscc,
            vehicle_registration=vehicle_registration,
            driver_phone=driver_phone,
            planned_dispatch_at=planned_dispatch_at,
            estimated_delivery_at=estimated_delivery_at,
            number=number,
            carrier_reference=carrier_reference,
            lines=lines,
            handling_units=handling_units,
            custom_fields=custom_fields,
            metadata=metadata,
        )

        shipment_create.additional_properties = d
        return shipment_create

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
