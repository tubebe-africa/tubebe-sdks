# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.consignment_input_transport_mode import (
    ConsignmentInputTransportMode,
    check_consignment_input_transport_mode,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.consignment_party_input import ConsignmentPartyInput
    from ..models.incoterm import Incoterm


T = TypeVar("T", bound="ConsignmentInput")


@_attrs_define
class ConsignmentInput:
    """Create (number, buyer, destination_country, ports and mode required) or change; the buyer, ports and mode only while
    a draft.

    """

    number: str | Unset = UNSET
    buyer: ConsignmentPartyInput | Unset = UNSET
    destination_country: str | Unset = UNSET
    port_of_loading: str | Unset = UNSET
    """ UN/LOCODE, e.g. KENBO (Jomo Kenyatta International Airport), KEMBA (Mombasa). """
    port_of_discharge: str | Unset = UNSET
    """ UN/LOCODE, e.g. KENBO (Jomo Kenyatta International Airport), KEMBA (Mombasa). """
    transport_mode: ConsignmentInputTransportMode | Unset = UNSET
    carrier: ConsignmentPartyInput | Unset = UNSET
    transport_reference: str | Unset = UNSET
    container_number: str | Unset = UNSET
    seal_number: str | Unset = UNSET
    planned_departure: datetime.datetime | Unset = UNSET
    temperature_profile_id: str | Unset = UNSET
    """ The buyer's specification (or your profile) for this consignment. """
    order_ids: list[str] | Unset = UNSET
    incoterm: Incoterm | Unset = UNSET
    """ An Incoterms® 2020 rule with its named place (roadmap 20.25; international_trade_terms_enabled; off, a
    request that carries one is refused with 422 unknown_field). Information on the trade: Tubebe never changes a
    custodian, an owner, a price or a payment because of it. On a consignment the trace shows where risk passes
    under it (risk_transfer). """

    def to_dict(self) -> dict[str, Any]:
        number = self.number

        buyer: dict[str, Any] | Unset = UNSET
        if not isinstance(self.buyer, Unset):
            buyer = self.buyer.to_dict()

        destination_country = self.destination_country

        port_of_loading = self.port_of_loading

        port_of_discharge = self.port_of_discharge

        transport_mode: str | Unset = UNSET
        if not isinstance(self.transport_mode, Unset):
            transport_mode = self.transport_mode

        carrier: dict[str, Any] | Unset = UNSET
        if not isinstance(self.carrier, Unset):
            carrier = self.carrier.to_dict()

        transport_reference = self.transport_reference

        container_number = self.container_number

        seal_number = self.seal_number

        planned_departure: str | Unset = UNSET
        if not isinstance(self.planned_departure, Unset):
            planned_departure = self.planned_departure.isoformat()

        temperature_profile_id = self.temperature_profile_id

        order_ids: list[str] | Unset = UNSET
        if not isinstance(self.order_ids, Unset):
            order_ids = self.order_ids

        incoterm: dict[str, Any] | Unset = UNSET
        if not isinstance(self.incoterm, Unset):
            incoterm = self.incoterm.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if number is not UNSET:
            field_dict["number"] = number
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
        if carrier is not UNSET:
            field_dict["carrier"] = carrier
        if transport_reference is not UNSET:
            field_dict["transport_reference"] = transport_reference
        if container_number is not UNSET:
            field_dict["container_number"] = container_number
        if seal_number is not UNSET:
            field_dict["seal_number"] = seal_number
        if planned_departure is not UNSET:
            field_dict["planned_departure"] = planned_departure
        if temperature_profile_id is not UNSET:
            field_dict["temperature_profile_id"] = temperature_profile_id
        if order_ids is not UNSET:
            field_dict["order_ids"] = order_ids
        if incoterm is not UNSET:
            field_dict["incoterm"] = incoterm

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.consignment_party_input import (
            ConsignmentPartyInput,
        )
        from ..models.incoterm import Incoterm

        d = dict(src_dict)
        number = d.pop("number", UNSET)

        _buyer = d.pop("buyer", UNSET)
        buyer: ConsignmentPartyInput | Unset
        if isinstance(_buyer, Unset):
            buyer = UNSET
        else:
            buyer = ConsignmentPartyInput.from_dict(_buyer)

        destination_country = d.pop("destination_country", UNSET)

        port_of_loading = d.pop("port_of_loading", UNSET)

        port_of_discharge = d.pop("port_of_discharge", UNSET)

        _transport_mode = d.pop("transport_mode", UNSET)
        transport_mode: ConsignmentInputTransportMode | Unset
        if isinstance(_transport_mode, Unset):
            transport_mode = UNSET
        else:
            transport_mode = check_consignment_input_transport_mode(_transport_mode)

        _carrier = d.pop("carrier", UNSET)
        carrier: ConsignmentPartyInput | Unset
        if isinstance(_carrier, Unset):
            carrier = UNSET
        else:
            carrier = ConsignmentPartyInput.from_dict(_carrier)

        transport_reference = d.pop("transport_reference", UNSET)

        container_number = d.pop("container_number", UNSET)

        seal_number = d.pop("seal_number", UNSET)

        _planned_departure = d.pop("planned_departure", UNSET)
        planned_departure: datetime.datetime | Unset
        if isinstance(_planned_departure, Unset):
            planned_departure = UNSET
        else:
            planned_departure = datetime.datetime.fromisoformat(_planned_departure)

        temperature_profile_id = d.pop("temperature_profile_id", UNSET)

        order_ids = cast(list[str], d.pop("order_ids", UNSET))

        _incoterm = d.pop("incoterm", UNSET)
        incoterm: Incoterm | Unset
        if isinstance(_incoterm, Unset):
            incoterm = UNSET
        else:
            incoterm = Incoterm.from_dict(_incoterm)

        consignment_input = cls(
            number=number,
            buyer=buyer,
            destination_country=destination_country,
            port_of_loading=port_of_loading,
            port_of_discharge=port_of_discharge,
            transport_mode=transport_mode,
            carrier=carrier,
            transport_reference=transport_reference,
            container_number=container_number,
            seal_number=seal_number,
            planned_departure=planned_departure,
            temperature_profile_id=temperature_profile_id,
            order_ids=order_ids,
            incoterm=incoterm,
        )

        return consignment_input
