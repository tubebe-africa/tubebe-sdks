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
    from ..models.incoterm import Incoterm
    from ..models.shared_consignment_consignment_buyer import (
        SharedConsignmentConsignmentBuyer,
    )


T = TypeVar("T", bound="SharedConsignmentConsignment")


@_attrs_define
class SharedConsignmentConsignment:
    id: str | Unset = UNSET
    number: str | Unset = UNSET
    status: str | Unset = UNSET
    buyer: SharedConsignmentConsignmentBuyer | Unset = UNSET
    destination_country: str | Unset = UNSET
    port_of_loading: str | Unset = UNSET
    port_of_discharge: str | Unset = UNSET
    transport_mode: str | Unset = UNSET
    carrier_name: str | Unset = UNSET
    transport_reference: str | Unset = UNSET
    container_number: str | Unset = UNSET
    planned_departure: datetime.datetime | Unset = UNSET
    departed_at: datetime.datetime | Unset = UNSET
    arrived_at: datetime.datetime | Unset = UNSET
    closed_at: datetime.datetime | Unset = UNSET
    incoterm: Incoterm | Unset = UNSET
    """ An Incoterms® 2020 rule with its named place (roadmap 20.25; international_trade_terms_enabled; off, a
    request that carries one is refused with 422 unknown_field). Information on the trade: Tubebe never changes a
    custodian, an owner, a price or a payment because of it. On a consignment the trace shows where risk passes
    under it (risk_transfer). """

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        number = self.number

        status = self.status

        buyer: dict[str, Any] | Unset = UNSET
        if not isinstance(self.buyer, Unset):
            buyer = self.buyer.to_dict()

        destination_country = self.destination_country

        port_of_loading = self.port_of_loading

        port_of_discharge = self.port_of_discharge

        transport_mode = self.transport_mode

        carrier_name = self.carrier_name

        transport_reference = self.transport_reference

        container_number = self.container_number

        planned_departure: str | Unset = UNSET
        if not isinstance(self.planned_departure, Unset):
            planned_departure = self.planned_departure.isoformat()

        departed_at: str | Unset = UNSET
        if not isinstance(self.departed_at, Unset):
            departed_at = self.departed_at.isoformat()

        arrived_at: str | Unset = UNSET
        if not isinstance(self.arrived_at, Unset):
            arrived_at = self.arrived_at.isoformat()

        closed_at: str | Unset = UNSET
        if not isinstance(self.closed_at, Unset):
            closed_at = self.closed_at.isoformat()

        incoterm: dict[str, Any] | Unset = UNSET
        if not isinstance(self.incoterm, Unset):
            incoterm = self.incoterm.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if number is not UNSET:
            field_dict["number"] = number
        if status is not UNSET:
            field_dict["status"] = status
        if buyer is not UNSET:
            field_dict["buyer"] = buyer
        if destination_country is not UNSET:
            field_dict["destination_country"] = destination_country
        if port_of_loading is not UNSET:
            field_dict["port_of_loading"] = port_of_loading
        if port_of_discharge is not UNSET:
            field_dict["port_of_discharge"] = port_of_discharge
        if transport_mode is not UNSET:
            field_dict["transport_mode"] = transport_mode
        if carrier_name is not UNSET:
            field_dict["carrier_name"] = carrier_name
        if transport_reference is not UNSET:
            field_dict["transport_reference"] = transport_reference
        if container_number is not UNSET:
            field_dict["container_number"] = container_number
        if planned_departure is not UNSET:
            field_dict["planned_departure"] = planned_departure
        if departed_at is not UNSET:
            field_dict["departed_at"] = departed_at
        if arrived_at is not UNSET:
            field_dict["arrived_at"] = arrived_at
        if closed_at is not UNSET:
            field_dict["closed_at"] = closed_at
        if incoterm is not UNSET:
            field_dict["incoterm"] = incoterm

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.incoterm import Incoterm
        from ..models.shared_consignment_consignment_buyer import (
            SharedConsignmentConsignmentBuyer,
        )

        d = dict(src_dict)
        id = d.pop("id", UNSET)

        number = d.pop("number", UNSET)

        status = d.pop("status", UNSET)

        _buyer = d.pop("buyer", UNSET)
        buyer: SharedConsignmentConsignmentBuyer | Unset
        if isinstance(_buyer, Unset):
            buyer = UNSET
        else:
            buyer = SharedConsignmentConsignmentBuyer.from_dict(_buyer)

        destination_country = d.pop("destination_country", UNSET)

        port_of_loading = d.pop("port_of_loading", UNSET)

        port_of_discharge = d.pop("port_of_discharge", UNSET)

        transport_mode = d.pop("transport_mode", UNSET)

        carrier_name = d.pop("carrier_name", UNSET)

        transport_reference = d.pop("transport_reference", UNSET)

        container_number = d.pop("container_number", UNSET)

        _planned_departure = d.pop("planned_departure", UNSET)
        planned_departure: datetime.datetime | Unset
        if isinstance(_planned_departure, Unset):
            planned_departure = UNSET
        else:
            planned_departure = datetime.datetime.fromisoformat(_planned_departure)

        _departed_at = d.pop("departed_at", UNSET)
        departed_at: datetime.datetime | Unset
        if isinstance(_departed_at, Unset):
            departed_at = UNSET
        else:
            departed_at = datetime.datetime.fromisoformat(_departed_at)

        _arrived_at = d.pop("arrived_at", UNSET)
        arrived_at: datetime.datetime | Unset
        if isinstance(_arrived_at, Unset):
            arrived_at = UNSET
        else:
            arrived_at = datetime.datetime.fromisoformat(_arrived_at)

        _closed_at = d.pop("closed_at", UNSET)
        closed_at: datetime.datetime | Unset
        if isinstance(_closed_at, Unset):
            closed_at = UNSET
        else:
            closed_at = datetime.datetime.fromisoformat(_closed_at)

        _incoterm = d.pop("incoterm", UNSET)
        incoterm: Incoterm | Unset
        if isinstance(_incoterm, Unset):
            incoterm = UNSET
        else:
            incoterm = Incoterm.from_dict(_incoterm)

        shared_consignment_consignment = cls(
            id=id,
            number=number,
            status=status,
            buyer=buyer,
            destination_country=destination_country,
            port_of_loading=port_of_loading,
            port_of_discharge=port_of_discharge,
            transport_mode=transport_mode,
            carrier_name=carrier_name,
            transport_reference=transport_reference,
            container_number=container_number,
            planned_departure=planned_departure,
            departed_at=departed_at,
            arrived_at=arrived_at,
            closed_at=closed_at,
            incoterm=incoterm,
        )

        return shared_consignment_consignment
