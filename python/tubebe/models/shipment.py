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

from ..models.shipment_delivery_outcome_type_1 import (
    ShipmentDeliveryOutcomeType1,
    check_shipment_delivery_outcome_type_1,
)
from ..models.shipment_delivery_outcome_type_2_type_1 import (
    ShipmentDeliveryOutcomeType2Type1,
    check_shipment_delivery_outcome_type_2_type_1,
)
from ..models.shipment_delivery_outcome_type_3_type_1 import (
    ShipmentDeliveryOutcomeType3Type1,
    check_shipment_delivery_outcome_type_3_type_1,
)
from ..models.shipment_status import ShipmentStatus, check_shipment_status
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.agreed_carriage_price import AgreedCarriagePrice
    from ..models.counterparty_summary import CounterpartySummary
    from ..models.custom_fields import CustomFields
    from ..models.handling_unit import HandlingUnit
    from ..models.metadata import Metadata
    from ..models.open_order_line import OpenOrderLine
    from ..models.order_reference import OrderReference
    from ..models.shipment_driver import ShipmentDriver
    from ..models.shipment_line import ShipmentLine
    from ..models.tracking_event import TrackingEvent


T = TypeVar("T", bound="Shipment")


@_attrs_define
class Shipment:
    id: str
    object_: Literal["shipment"]
    shipper_id: str
    """ Organisation shipping the goods (usually the supplier). """
    order_ids: list[str]
    status: ShipmentStatus
    """ booked → dispatched → in_transit → delivered; exception can occur in transit (a later in_transit update
    recovers it); cancellable until dispatched. """
    created_at: datetime.datetime
    carrier_id: str | Unset = UNSET
    """ Carrier organisation, once assigned. """
    consignee_id: str | Unset = UNSET
    """ Organisation receiving the goods: the buyer of the shipment's orders. """
    shipper: CounterpartySummary | Unset = UNSET
    """ A party to an order, shipment or invoice, as a list row shows it: only fields of the directory profile that
    GET /organizations/{organization_id} returns for a counterparty, so it never shows more than that profile (no
    tax PIN, registration number, GLN, address or contact). The names are withheld from AI agent credentials (agent
    projection; a sole trader's name is personal data). Your own organisation appears the same way. """
    carrier: CounterpartySummary | Unset = UNSET
    """ A party to an order, shipment or invoice, as a list row shows it: only fields of the directory profile that
    GET /organizations/{organization_id} returns for a counterparty, so it never shows more than that profile (no
    tax PIN, registration number, GLN, address or contact). The names are withheld from AI agent credentials (agent
    projection; a sole trader's name is personal data). Your own organisation appears the same way. """
    consignee: CounterpartySummary | Unset = UNSET
    """ A party to an order, shipment or invoice, as a list row shows it: only fields of the directory profile that
    GET /organizations/{organization_id} returns for a counterparty, so it never shows more than that profile (no
    tax PIN, registration number, GLN, address or contact). The names are withheld from AI agent credentials (agent
    projection; a sole trader's name is personal data). Your own organisation appears the same way. """
    orders: list[OrderReference] | Unset = UNSET
    """ The orders of order_ids, in the same order, with the buyer's PO numbers. In API responses and in every
    shipment.* event (since 2026-10-25), so a receiver can match the PO without reading the order. """
    trade_ids: list[str] | Unset = UNSET
    """ The trades this shipment carries. """
    origin_location_id: str | Unset = UNSET
    destination_location_id: str | Unset = UNSET
    number: str | Unset = UNSET
    """ The shipper's despatch advice number, unique per shipper (UBL DespatchAdvice ID). """
    carrier_reference: str | Unset = UNSET
    """ Waybill or consignment number; the carrier can add it at dispatch. """
    lines: list[ShipmentLine] | Unset = UNSET
    """ What the shipment carries per order line (UBL DespatchLine). Empty when not declared. """
    handling_units: list[HandlingUnit] | Unset = UNSET
    """ Labelled logistic units (pallets, cartons), each with its SSCC. """
    delivery_outcome: (
        None
        | ShipmentDeliveryOutcomeType1
        | ShipmentDeliveryOutcomeType2Type1
        | ShipmentDeliveryOutcomeType3Type1
        | Unset
    ) = UNSET
    """ The status of the shipment's latest delivery (ePOD); null before any. A partially_completed handover leaves
    the shipment delivered, and lines[].received_quantity shows the variance. """
    open_order_lines: list[OpenOrderLine] | Unset = UNSET
    """ Only for a dispatched, in-transit or exception shipment without despatch lines: the lines still open on its
    orders (quantities and products, never prices), which a partially_completed delivery may name. A completed
    delivery without lines is refused (422 lines_required) while another shipment of its orders is open. """
    cancellation_reason: str | Unset = UNSET
    """ Why the shipper cancelled. """
    estimated_arrival_at: datetime.datetime | Unset = UNSET
    """ The latest estimate from a tracking update. """
    last_tracking_event: TrackingEvent | Unset = UNSET
    """ A progress report between dispatch and delivery (EPCIS biz_step transporting). The position is a place name,
    never GPS. """
    sscc: str | Unset = UNSET
    """ GS1 SSCC of the logistic unit, if labelled. """
    vehicle_registration: str | Unset = UNSET
    driver_phone: str | Unset = UNSET
    """ E.164 for the shipper; in responses to other parties the middle digits are masked with *, for example
    +254*******23. Never in a response to an AI agent credential (driver_phone_last3 instead). """
    driver_phone_last3: str | Unset = UNSET
    """ Only in responses to an AI agent credential, in place of driver_phone: its last three characters as the
    caller would see it (agent projection). """
    driver_assigned: bool | Unset = UNSET
    """ Whether the organisation that drives the shipment (its carrier, or its shipper when no carrier is named) has
    assigned one of its drivers (POST /shipments/{id}/assign-driver). Every party sees it; only that organisation
    sees who (driver). """
    driver: ShipmentDriver | Unset = UNSET
    """ The person of the organisation driving the shipment who is assigned to it. A person whose only access to
    shipments is the driver role sees, and records deliveries for, only the shipments assigned to them. """
    planned_dispatch_at: datetime.datetime | Unset = UNSET
    estimated_dispatch_at: datetime.datetime | Unset = UNSET
    """ When the goods are expected to leave: the planned dispatch (planned_dispatch_at). Pairs with dispatched_at.
    """
    dispatched_at: datetime.datetime | Unset = UNSET
    estimated_delivery_at: datetime.datetime | Unset = UNSET
    """ When the goods are expected to arrive: the shipper's estimate when booking, replaced by a new one at
    dispatch and by every tracking update that gives one (estimated_arrival_at). Pairs with delivered_at. """
    delivered_at: datetime.datetime | Unset = UNSET
    agreed_carriage_price: AgreedCarriagePrice | Unset = UNSET
    """ The price of the carriage quote the shipper accepted. It never changes: a later rate card version does not
    touch it. Shown to the shipment's shipper and carrier only. """
    custom_fields: CustomFields | Unset = UNSET
    """ Namespaced custom fields (`<namespace>.<field>`), typed and validated against the organisation's
    definitions. """
    metadata: Metadata | Unset = UNSET
    """ Up to 50 caller-defined string pairs for your own references. Never interpreted by Tubebe. """
    updated_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        object_ = self.object_

        shipper_id = self.shipper_id

        order_ids = self.order_ids

        status: str = self.status

        created_at = self.created_at.isoformat()

        carrier_id = self.carrier_id

        consignee_id = self.consignee_id

        shipper: dict[str, Any] | Unset = UNSET
        if not isinstance(self.shipper, Unset):
            shipper = self.shipper.to_dict()

        carrier: dict[str, Any] | Unset = UNSET
        if not isinstance(self.carrier, Unset):
            carrier = self.carrier.to_dict()

        consignee: dict[str, Any] | Unset = UNSET
        if not isinstance(self.consignee, Unset):
            consignee = self.consignee.to_dict()

        orders: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.orders, Unset):
            orders = []
            for orders_item_data in self.orders:
                orders_item = orders_item_data.to_dict()
                orders.append(orders_item)

        trade_ids: list[str] | Unset = UNSET
        if not isinstance(self.trade_ids, Unset):
            trade_ids = self.trade_ids

        origin_location_id = self.origin_location_id

        destination_location_id = self.destination_location_id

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

        delivery_outcome: None | str | Unset
        if isinstance(self.delivery_outcome, Unset):
            delivery_outcome = UNSET
        elif (
            isinstance(self.delivery_outcome, str)
            or isinstance(self.delivery_outcome, str)
            or isinstance(self.delivery_outcome, str)
        ):
            delivery_outcome = self.delivery_outcome
        else:
            delivery_outcome = self.delivery_outcome

        open_order_lines: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.open_order_lines, Unset):
            open_order_lines = []
            for open_order_lines_item_data in self.open_order_lines:
                open_order_lines_item = open_order_lines_item_data.to_dict()
                open_order_lines.append(open_order_lines_item)

        cancellation_reason = self.cancellation_reason

        estimated_arrival_at: str | Unset = UNSET
        if not isinstance(self.estimated_arrival_at, Unset):
            estimated_arrival_at = self.estimated_arrival_at.isoformat()

        last_tracking_event: dict[str, Any] | Unset = UNSET
        if not isinstance(self.last_tracking_event, Unset):
            last_tracking_event = self.last_tracking_event.to_dict()

        sscc = self.sscc

        vehicle_registration = self.vehicle_registration

        driver_phone = self.driver_phone

        driver_phone_last3 = self.driver_phone_last3

        driver_assigned = self.driver_assigned

        driver: dict[str, Any] | Unset = UNSET
        if not isinstance(self.driver, Unset):
            driver = self.driver.to_dict()

        planned_dispatch_at: str | Unset = UNSET
        if not isinstance(self.planned_dispatch_at, Unset):
            planned_dispatch_at = self.planned_dispatch_at.isoformat()

        estimated_dispatch_at: str | Unset = UNSET
        if not isinstance(self.estimated_dispatch_at, Unset):
            estimated_dispatch_at = self.estimated_dispatch_at.isoformat()

        dispatched_at: str | Unset = UNSET
        if not isinstance(self.dispatched_at, Unset):
            dispatched_at = self.dispatched_at.isoformat()

        estimated_delivery_at: str | Unset = UNSET
        if not isinstance(self.estimated_delivery_at, Unset):
            estimated_delivery_at = self.estimated_delivery_at.isoformat()

        delivered_at: str | Unset = UNSET
        if not isinstance(self.delivered_at, Unset):
            delivered_at = self.delivered_at.isoformat()

        agreed_carriage_price: dict[str, Any] | Unset = UNSET
        if not isinstance(self.agreed_carriage_price, Unset):
            agreed_carriage_price = self.agreed_carriage_price.to_dict()

        custom_fields: dict[str, Any] | Unset = UNSET
        if not isinstance(self.custom_fields, Unset):
            custom_fields = self.custom_fields.to_dict()

        metadata: dict[str, Any] | Unset = UNSET
        if not isinstance(self.metadata, Unset):
            metadata = self.metadata.to_dict()

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "object": object_,
                "shipper_id": shipper_id,
                "order_ids": order_ids,
                "status": status,
                "created_at": created_at,
            }
        )
        if carrier_id is not UNSET:
            field_dict["carrier_id"] = carrier_id
        if consignee_id is not UNSET:
            field_dict["consignee_id"] = consignee_id
        if shipper is not UNSET:
            field_dict["shipper"] = shipper
        if carrier is not UNSET:
            field_dict["carrier"] = carrier
        if consignee is not UNSET:
            field_dict["consignee"] = consignee
        if orders is not UNSET:
            field_dict["orders"] = orders
        if trade_ids is not UNSET:
            field_dict["trade_ids"] = trade_ids
        if origin_location_id is not UNSET:
            field_dict["origin_location_id"] = origin_location_id
        if destination_location_id is not UNSET:
            field_dict["destination_location_id"] = destination_location_id
        if number is not UNSET:
            field_dict["number"] = number
        if carrier_reference is not UNSET:
            field_dict["carrier_reference"] = carrier_reference
        if lines is not UNSET:
            field_dict["lines"] = lines
        if handling_units is not UNSET:
            field_dict["handling_units"] = handling_units
        if delivery_outcome is not UNSET:
            field_dict["delivery_outcome"] = delivery_outcome
        if open_order_lines is not UNSET:
            field_dict["open_order_lines"] = open_order_lines
        if cancellation_reason is not UNSET:
            field_dict["cancellation_reason"] = cancellation_reason
        if estimated_arrival_at is not UNSET:
            field_dict["estimated_arrival_at"] = estimated_arrival_at
        if last_tracking_event is not UNSET:
            field_dict["last_tracking_event"] = last_tracking_event
        if sscc is not UNSET:
            field_dict["sscc"] = sscc
        if vehicle_registration is not UNSET:
            field_dict["vehicle_registration"] = vehicle_registration
        if driver_phone is not UNSET:
            field_dict["driver_phone"] = driver_phone
        if driver_phone_last3 is not UNSET:
            field_dict["driver_phone_last3"] = driver_phone_last3
        if driver_assigned is not UNSET:
            field_dict["driver_assigned"] = driver_assigned
        if driver is not UNSET:
            field_dict["driver"] = driver
        if planned_dispatch_at is not UNSET:
            field_dict["planned_dispatch_at"] = planned_dispatch_at
        if estimated_dispatch_at is not UNSET:
            field_dict["estimated_dispatch_at"] = estimated_dispatch_at
        if dispatched_at is not UNSET:
            field_dict["dispatched_at"] = dispatched_at
        if estimated_delivery_at is not UNSET:
            field_dict["estimated_delivery_at"] = estimated_delivery_at
        if delivered_at is not UNSET:
            field_dict["delivered_at"] = delivered_at
        if agreed_carriage_price is not UNSET:
            field_dict["agreed_carriage_price"] = agreed_carriage_price
        if custom_fields is not UNSET:
            field_dict["custom_fields"] = custom_fields
        if metadata is not UNSET:
            field_dict["metadata"] = metadata
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.agreed_carriage_price import AgreedCarriagePrice
        from ..models.counterparty_summary import CounterpartySummary
        from ..models.custom_fields import CustomFields
        from ..models.handling_unit import HandlingUnit
        from ..models.metadata import Metadata
        from ..models.open_order_line import OpenOrderLine
        from ..models.order_reference import OrderReference
        from ..models.shipment_driver import ShipmentDriver
        from ..models.shipment_line import ShipmentLine
        from ..models.tracking_event import TrackingEvent

        d = dict(src_dict)
        id = d.pop("id")

        object_ = cast(Literal["shipment"], d.pop("object"))
        if object_ != "shipment":
            raise ValueError(f"object must match const 'shipment', got '{object_}'")

        shipper_id = d.pop("shipper_id")

        order_ids = cast(list[str], d.pop("order_ids"))

        status = check_shipment_status(d.pop("status"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        carrier_id = d.pop("carrier_id", UNSET)

        consignee_id = d.pop("consignee_id", UNSET)

        _shipper = d.pop("shipper", UNSET)
        shipper: CounterpartySummary | Unset
        if isinstance(_shipper, Unset):
            shipper = UNSET
        else:
            shipper = CounterpartySummary.from_dict(_shipper)

        _carrier = d.pop("carrier", UNSET)
        carrier: CounterpartySummary | Unset
        if isinstance(_carrier, Unset):
            carrier = UNSET
        else:
            carrier = CounterpartySummary.from_dict(_carrier)

        _consignee = d.pop("consignee", UNSET)
        consignee: CounterpartySummary | Unset
        if isinstance(_consignee, Unset):
            consignee = UNSET
        else:
            consignee = CounterpartySummary.from_dict(_consignee)

        _orders = d.pop("orders", UNSET)
        orders: list[OrderReference] | Unset = UNSET
        if _orders is not UNSET:
            orders = []
            for orders_item_data in _orders:
                orders_item = OrderReference.from_dict(orders_item_data)

                orders.append(orders_item)

        trade_ids = cast(list[str], d.pop("trade_ids", UNSET))

        origin_location_id = d.pop("origin_location_id", UNSET)

        destination_location_id = d.pop("destination_location_id", UNSET)

        number = d.pop("number", UNSET)

        carrier_reference = d.pop("carrier_reference", UNSET)

        _lines = d.pop("lines", UNSET)
        lines: list[ShipmentLine] | Unset = UNSET
        if _lines is not UNSET:
            lines = []
            for lines_item_data in _lines:
                lines_item = ShipmentLine.from_dict(lines_item_data)

                lines.append(lines_item)

        _handling_units = d.pop("handling_units", UNSET)
        handling_units: list[HandlingUnit] | Unset = UNSET
        if _handling_units is not UNSET:
            handling_units = []
            for handling_units_item_data in _handling_units:
                handling_units_item = HandlingUnit.from_dict(handling_units_item_data)

                handling_units.append(handling_units_item)

        def _parse_delivery_outcome(
            data: object,
        ) -> (
            None
            | ShipmentDeliveryOutcomeType1
            | ShipmentDeliveryOutcomeType2Type1
            | ShipmentDeliveryOutcomeType3Type1
            | Unset
        ):
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                delivery_outcome_type_1 = check_shipment_delivery_outcome_type_1(data)

                return delivery_outcome_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                delivery_outcome_type_2_type_1 = (
                    check_shipment_delivery_outcome_type_2_type_1(data)
                )

                return delivery_outcome_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                delivery_outcome_type_3_type_1 = (
                    check_shipment_delivery_outcome_type_3_type_1(data)
                )

                return delivery_outcome_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                None
                | ShipmentDeliveryOutcomeType1
                | ShipmentDeliveryOutcomeType2Type1
                | ShipmentDeliveryOutcomeType3Type1
                | Unset,
                data,
            )

        delivery_outcome = _parse_delivery_outcome(d.pop("delivery_outcome", UNSET))

        _open_order_lines = d.pop("open_order_lines", UNSET)
        open_order_lines: list[OpenOrderLine] | Unset = UNSET
        if _open_order_lines is not UNSET:
            open_order_lines = []
            for open_order_lines_item_data in _open_order_lines:
                open_order_lines_item = OpenOrderLine.from_dict(
                    open_order_lines_item_data
                )

                open_order_lines.append(open_order_lines_item)

        cancellation_reason = d.pop("cancellation_reason", UNSET)

        _estimated_arrival_at = d.pop("estimated_arrival_at", UNSET)
        estimated_arrival_at: datetime.datetime | Unset
        if isinstance(_estimated_arrival_at, Unset):
            estimated_arrival_at = UNSET
        else:
            estimated_arrival_at = datetime.datetime.fromisoformat(
                _estimated_arrival_at
            )

        _last_tracking_event = d.pop("last_tracking_event", UNSET)
        last_tracking_event: TrackingEvent | Unset
        if isinstance(_last_tracking_event, Unset):
            last_tracking_event = UNSET
        else:
            last_tracking_event = TrackingEvent.from_dict(_last_tracking_event)

        sscc = d.pop("sscc", UNSET)

        vehicle_registration = d.pop("vehicle_registration", UNSET)

        driver_phone = d.pop("driver_phone", UNSET)

        driver_phone_last3 = d.pop("driver_phone_last3", UNSET)

        driver_assigned = d.pop("driver_assigned", UNSET)

        _driver = d.pop("driver", UNSET)
        driver: ShipmentDriver | Unset
        if isinstance(_driver, Unset):
            driver = UNSET
        else:
            driver = ShipmentDriver.from_dict(_driver)

        _planned_dispatch_at = d.pop("planned_dispatch_at", UNSET)
        planned_dispatch_at: datetime.datetime | Unset
        if isinstance(_planned_dispatch_at, Unset):
            planned_dispatch_at = UNSET
        else:
            planned_dispatch_at = datetime.datetime.fromisoformat(_planned_dispatch_at)

        _estimated_dispatch_at = d.pop("estimated_dispatch_at", UNSET)
        estimated_dispatch_at: datetime.datetime | Unset
        if isinstance(_estimated_dispatch_at, Unset):
            estimated_dispatch_at = UNSET
        else:
            estimated_dispatch_at = datetime.datetime.fromisoformat(
                _estimated_dispatch_at
            )

        _dispatched_at = d.pop("dispatched_at", UNSET)
        dispatched_at: datetime.datetime | Unset
        if isinstance(_dispatched_at, Unset):
            dispatched_at = UNSET
        else:
            dispatched_at = datetime.datetime.fromisoformat(_dispatched_at)

        _estimated_delivery_at = d.pop("estimated_delivery_at", UNSET)
        estimated_delivery_at: datetime.datetime | Unset
        if isinstance(_estimated_delivery_at, Unset):
            estimated_delivery_at = UNSET
        else:
            estimated_delivery_at = datetime.datetime.fromisoformat(
                _estimated_delivery_at
            )

        _delivered_at = d.pop("delivered_at", UNSET)
        delivered_at: datetime.datetime | Unset
        if isinstance(_delivered_at, Unset):
            delivered_at = UNSET
        else:
            delivered_at = datetime.datetime.fromisoformat(_delivered_at)

        _agreed_carriage_price = d.pop("agreed_carriage_price", UNSET)
        agreed_carriage_price: AgreedCarriagePrice | Unset
        if isinstance(_agreed_carriage_price, Unset):
            agreed_carriage_price = UNSET
        else:
            agreed_carriage_price = AgreedCarriagePrice.from_dict(
                _agreed_carriage_price
            )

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

        _updated_at = d.pop("updated_at", UNSET)
        updated_at: datetime.datetime | Unset
        if isinstance(_updated_at, Unset):
            updated_at = UNSET
        else:
            updated_at = datetime.datetime.fromisoformat(_updated_at)

        shipment = cls(
            id=id,
            object_=object_,
            shipper_id=shipper_id,
            order_ids=order_ids,
            status=status,
            created_at=created_at,
            carrier_id=carrier_id,
            consignee_id=consignee_id,
            shipper=shipper,
            carrier=carrier,
            consignee=consignee,
            orders=orders,
            trade_ids=trade_ids,
            origin_location_id=origin_location_id,
            destination_location_id=destination_location_id,
            number=number,
            carrier_reference=carrier_reference,
            lines=lines,
            handling_units=handling_units,
            delivery_outcome=delivery_outcome,
            open_order_lines=open_order_lines,
            cancellation_reason=cancellation_reason,
            estimated_arrival_at=estimated_arrival_at,
            last_tracking_event=last_tracking_event,
            sscc=sscc,
            vehicle_registration=vehicle_registration,
            driver_phone=driver_phone,
            driver_phone_last3=driver_phone_last3,
            driver_assigned=driver_assigned,
            driver=driver,
            planned_dispatch_at=planned_dispatch_at,
            estimated_dispatch_at=estimated_dispatch_at,
            dispatched_at=dispatched_at,
            estimated_delivery_at=estimated_delivery_at,
            delivered_at=delivered_at,
            agreed_carriage_price=agreed_carriage_price,
            custom_fields=custom_fields,
            metadata=metadata,
            updated_at=updated_at,
        )

        shipment.additional_properties = d
        return shipment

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
