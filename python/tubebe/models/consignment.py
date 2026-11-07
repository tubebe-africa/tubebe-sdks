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

from ..models.consignment_status import ConsignmentStatus, check_consignment_status
from ..models.consignment_transport_mode import (
    ConsignmentTransportMode,
    check_consignment_transport_mode,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.consignment_documents_item import ConsignmentDocumentsItem
    from ..models.consignment_lots_item import ConsignmentLotsItem
    from ..models.consignment_party import ConsignmentParty
    from ..models.consignment_shipments_item import ConsignmentShipmentsItem
    from ..models.incoterm import Incoterm


T = TypeVar("T", bound="Consignment")


@_attrs_define
class Consignment:
    """An export consignment: its lots, its domestic legs (shipments) and document references (numbers, never files).
    source, external_reference and verification_status are the seam for KenTrade, KEPHIS, AFA and AFA's National
    Horticulture Traceability System (NHTS): set by a later integration with the issuer named.

    """

    id: str
    object_: Literal["consignment"]
    number: str
    status: ConsignmentStatus
    buyer: ConsignmentParty
    destination_country: str
    port_of_loading: str
    """ UN/LOCODE, e.g. KENBO (Jomo Kenyatta International Airport), KEMBA (Mombasa). """
    port_of_discharge: str
    """ UN/LOCODE, e.g. KENBO (Jomo Kenyatta International Airport), KEMBA (Mombasa). """
    transport_mode: ConsignmentTransportMode
    lots: list[ConsignmentLotsItem]
    shipments: list[ConsignmentShipmentsItem]
    documents: list[ConsignmentDocumentsItem]
    created_at: datetime.datetime
    updated_at: datetime.datetime
    carrier: ConsignmentParty | Unset = UNSET
    transport_reference: None | str | Unset = UNSET
    container_number: None | str | Unset = UNSET
    seal_number: None | str | Unset = UNSET
    planned_departure: datetime.datetime | None | Unset = UNSET
    departed_at: datetime.datetime | None | Unset = UNSET
    arrived_at: datetime.datetime | None | Unset = UNSET
    closed_at: datetime.datetime | None | Unset = UNSET
    temperature_profile_id: None | str | Unset = UNSET
    order_ids: list[str] | Unset = UNSET
    cancellation_reason: None | str | Unset = UNSET
    incoterm: Incoterm | None | Unset = UNSET
    """ Roadmap 20.25: the Incoterm of the sale; null without one. Fixed once the consignment is ready. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.incoterm import Incoterm

        id = self.id

        object_ = self.object_

        number = self.number

        status: str = self.status

        buyer = self.buyer.to_dict()

        destination_country = self.destination_country

        port_of_loading = self.port_of_loading

        port_of_discharge = self.port_of_discharge

        transport_mode: str = self.transport_mode

        lots = []
        for lots_item_data in self.lots:
            lots_item = lots_item_data.to_dict()
            lots.append(lots_item)

        shipments = []
        for shipments_item_data in self.shipments:
            shipments_item = shipments_item_data.to_dict()
            shipments.append(shipments_item)

        documents = []
        for documents_item_data in self.documents:
            documents_item = documents_item_data.to_dict()
            documents.append(documents_item)

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        carrier: dict[str, Any] | Unset = UNSET
        if not isinstance(self.carrier, Unset):
            carrier = self.carrier.to_dict()

        transport_reference: None | str | Unset
        if isinstance(self.transport_reference, Unset):
            transport_reference = UNSET
        else:
            transport_reference = self.transport_reference

        container_number: None | str | Unset
        if isinstance(self.container_number, Unset):
            container_number = UNSET
        else:
            container_number = self.container_number

        seal_number: None | str | Unset
        if isinstance(self.seal_number, Unset):
            seal_number = UNSET
        else:
            seal_number = self.seal_number

        planned_departure: None | str | Unset
        if isinstance(self.planned_departure, Unset):
            planned_departure = UNSET
        elif isinstance(self.planned_departure, datetime.datetime):
            planned_departure = self.planned_departure.isoformat()
        else:
            planned_departure = self.planned_departure

        departed_at: None | str | Unset
        if isinstance(self.departed_at, Unset):
            departed_at = UNSET
        elif isinstance(self.departed_at, datetime.datetime):
            departed_at = self.departed_at.isoformat()
        else:
            departed_at = self.departed_at

        arrived_at: None | str | Unset
        if isinstance(self.arrived_at, Unset):
            arrived_at = UNSET
        elif isinstance(self.arrived_at, datetime.datetime):
            arrived_at = self.arrived_at.isoformat()
        else:
            arrived_at = self.arrived_at

        closed_at: None | str | Unset
        if isinstance(self.closed_at, Unset):
            closed_at = UNSET
        elif isinstance(self.closed_at, datetime.datetime):
            closed_at = self.closed_at.isoformat()
        else:
            closed_at = self.closed_at

        temperature_profile_id: None | str | Unset
        if isinstance(self.temperature_profile_id, Unset):
            temperature_profile_id = UNSET
        else:
            temperature_profile_id = self.temperature_profile_id

        order_ids: list[str] | Unset = UNSET
        if not isinstance(self.order_ids, Unset):
            order_ids = self.order_ids

        cancellation_reason: None | str | Unset
        if isinstance(self.cancellation_reason, Unset):
            cancellation_reason = UNSET
        else:
            cancellation_reason = self.cancellation_reason

        incoterm: dict[str, Any] | None | Unset
        if isinstance(self.incoterm, Unset):
            incoterm = UNSET
        elif isinstance(self.incoterm, Incoterm):
            incoterm = self.incoterm.to_dict()
        else:
            incoterm = self.incoterm

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "object": object_,
                "number": number,
                "status": status,
                "buyer": buyer,
                "destination_country": destination_country,
                "port_of_loading": port_of_loading,
                "port_of_discharge": port_of_discharge,
                "transport_mode": transport_mode,
                "lots": lots,
                "shipments": shipments,
                "documents": documents,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )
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
        if departed_at is not UNSET:
            field_dict["departed_at"] = departed_at
        if arrived_at is not UNSET:
            field_dict["arrived_at"] = arrived_at
        if closed_at is not UNSET:
            field_dict["closed_at"] = closed_at
        if temperature_profile_id is not UNSET:
            field_dict["temperature_profile_id"] = temperature_profile_id
        if order_ids is not UNSET:
            field_dict["order_ids"] = order_ids
        if cancellation_reason is not UNSET:
            field_dict["cancellation_reason"] = cancellation_reason
        if incoterm is not UNSET:
            field_dict["incoterm"] = incoterm

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.consignment_documents_item import (
            ConsignmentDocumentsItem,
        )
        from ..models.consignment_lots_item import ConsignmentLotsItem
        from ..models.consignment_party import ConsignmentParty
        from ..models.consignment_shipments_item import (
            ConsignmentShipmentsItem,
        )
        from ..models.incoterm import Incoterm

        d = dict(src_dict)
        id = d.pop("id")

        object_ = cast(Literal["consignment"], d.pop("object"))
        if object_ != "consignment":
            raise ValueError(f"object must match const 'consignment', got '{object_}'")

        number = d.pop("number")

        status = check_consignment_status(d.pop("status"))

        buyer = ConsignmentParty.from_dict(d.pop("buyer"))

        destination_country = d.pop("destination_country")

        port_of_loading = d.pop("port_of_loading")

        port_of_discharge = d.pop("port_of_discharge")

        transport_mode = check_consignment_transport_mode(d.pop("transport_mode"))

        lots = []
        _lots = d.pop("lots")
        for lots_item_data in _lots:
            lots_item = ConsignmentLotsItem.from_dict(lots_item_data)

            lots.append(lots_item)

        shipments = []
        _shipments = d.pop("shipments")
        for shipments_item_data in _shipments:
            shipments_item = ConsignmentShipmentsItem.from_dict(shipments_item_data)

            shipments.append(shipments_item)

        documents = []
        _documents = d.pop("documents")
        for documents_item_data in _documents:
            documents_item = ConsignmentDocumentsItem.from_dict(documents_item_data)

            documents.append(documents_item)

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        _carrier = d.pop("carrier", UNSET)
        carrier: ConsignmentParty | Unset
        if isinstance(_carrier, Unset):
            carrier = UNSET
        else:
            carrier = ConsignmentParty.from_dict(_carrier)

        def _parse_transport_reference(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        transport_reference = _parse_transport_reference(
            d.pop("transport_reference", UNSET)
        )

        def _parse_container_number(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        container_number = _parse_container_number(d.pop("container_number", UNSET))

        def _parse_seal_number(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        seal_number = _parse_seal_number(d.pop("seal_number", UNSET))

        def _parse_planned_departure(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_nullable_timestamp_type_0 = (
                    datetime.datetime.fromisoformat(data)
                )

                return componentsschemas_nullable_timestamp_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        planned_departure = _parse_planned_departure(d.pop("planned_departure", UNSET))

        def _parse_departed_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_nullable_timestamp_type_0 = (
                    datetime.datetime.fromisoformat(data)
                )

                return componentsschemas_nullable_timestamp_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        departed_at = _parse_departed_at(d.pop("departed_at", UNSET))

        def _parse_arrived_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_nullable_timestamp_type_0 = (
                    datetime.datetime.fromisoformat(data)
                )

                return componentsschemas_nullable_timestamp_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        arrived_at = _parse_arrived_at(d.pop("arrived_at", UNSET))

        def _parse_closed_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_nullable_timestamp_type_0 = (
                    datetime.datetime.fromisoformat(data)
                )

                return componentsschemas_nullable_timestamp_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        closed_at = _parse_closed_at(d.pop("closed_at", UNSET))

        def _parse_temperature_profile_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        temperature_profile_id = _parse_temperature_profile_id(
            d.pop("temperature_profile_id", UNSET)
        )

        order_ids = cast(list[str], d.pop("order_ids", UNSET))

        def _parse_cancellation_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cancellation_reason = _parse_cancellation_reason(
            d.pop("cancellation_reason", UNSET)
        )

        def _parse_incoterm(data: object) -> Incoterm | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                incoterm_type_0 = Incoterm.from_dict(data)

                return incoterm_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Incoterm | None | Unset, data)

        incoterm = _parse_incoterm(d.pop("incoterm", UNSET))

        consignment = cls(
            id=id,
            object_=object_,
            number=number,
            status=status,
            buyer=buyer,
            destination_country=destination_country,
            port_of_loading=port_of_loading,
            port_of_discharge=port_of_discharge,
            transport_mode=transport_mode,
            lots=lots,
            shipments=shipments,
            documents=documents,
            created_at=created_at,
            updated_at=updated_at,
            carrier=carrier,
            transport_reference=transport_reference,
            container_number=container_number,
            seal_number=seal_number,
            planned_departure=planned_departure,
            departed_at=departed_at,
            arrived_at=arrived_at,
            closed_at=closed_at,
            temperature_profile_id=temperature_profile_id,
            order_ids=order_ids,
            cancellation_reason=cancellation_reason,
            incoterm=incoterm,
        )

        consignment.additional_properties = d
        return consignment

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
