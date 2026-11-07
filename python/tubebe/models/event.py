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

from ..models.event_tubebeenv import EventTubebeenv, check_event_tubebeenv
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.event_data import EventData


T = TypeVar("T", bound="Event")


@_attrs_define
class Event:
    specversion: Literal["1.0"]
    id: str
    """ Unique; deduplicate deliveries on it. """
    source: str
    """ Producing collection, e.g. /v1/orders. """
    type_: str
    """ object.verb """
    subject: str
    """ ID of the object the event is about. """
    time: datetime.datetime
    datacontenttype: Literal["application/json"]
    tubebeorg: str
    """ CloudEvents extension: the organisation this delivery is addressed to. """
    tubebeenv: EventTubebeenv
    """ CloudEvents extension: environment. """
    data: EventData
    """ Snapshot of the object after the change (`data.object`), plus `data.epcis` (an EPCIS 2.0 event) for physical
    movements. """
    dataschema: str | Unset = UNSET
    """ Not sent yet: from when the developer docs host serves the event schemas (D1-6), the schema of this type and
    schema version, https://developers.tubebe.africa/schemas/events/<type>/v<tubebeschemaversion>.json. """
    tubebeversion: str | Unset = UNSET
    """ CloudEvents extension: API version the data is rendered in. """
    tubebeschemaversion: str | Unset = UNSET
    """ CloudEvents extension: the version of this event type's data schema (`schema_version` in the event
    catalogue), as it was when the event was written. It changes only when `data.object` of the type changes in a
    way an existing consumer could misread; additive changes keep it. Branch on (`type`, `tubebeschemaversion`).
    Always sent from 2026-10; a stored event from before has none: read it as 1. """
    tubebecorrelationid: str | Unset = UNSET
    """ CloudEvents extension: ties together every event one action caused. Always an ID Tubebe assigns, never one a
    caller sent: for an API call it is the `X-Correlation-Id` response header of that call; events written by
    Tubebe's own background work (the Order Orchestrator, expiries) share one ID per unit of work. Absent on events
    written before 2026-10. """
    tubebetradeid: str | Unset = UNSET
    """ CloudEvents extension (2026-10-25): the Trade Transaction ID (DS-156) when the subject belongs to exactly
    one trade (an accepted order, its shipment, delivery, invoice and payments). Absent when it belongs to none (an
    order not yet accepted, a stock item) or to several (a shipment of several orders): data.object.trade_ids then
    lists them, and GET /events?trade_id= still finds the event. """
    tubebedocnumber: str | Unset = UNSET
    """ CloudEvents extension (2026-10-25): the subject's business document number when it has one: Order.number
    (the buyer's PO number), Shipment.number (the despatch advice number) or Invoice.number. Lets a consumer route
    without reading data. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        specversion = self.specversion

        id = self.id

        source = self.source

        type_ = self.type_

        subject = self.subject

        time = self.time.isoformat()

        datacontenttype = self.datacontenttype

        tubebeorg = self.tubebeorg

        tubebeenv: str = self.tubebeenv

        data = self.data.to_dict()

        dataschema = self.dataschema

        tubebeversion = self.tubebeversion

        tubebeschemaversion = self.tubebeschemaversion

        tubebecorrelationid = self.tubebecorrelationid

        tubebetradeid = self.tubebetradeid

        tubebedocnumber = self.tubebedocnumber

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "specversion": specversion,
                "id": id,
                "source": source,
                "type": type_,
                "subject": subject,
                "time": time,
                "datacontenttype": datacontenttype,
                "tubebeorg": tubebeorg,
                "tubebeenv": tubebeenv,
                "data": data,
            }
        )
        if dataschema is not UNSET:
            field_dict["dataschema"] = dataschema
        if tubebeversion is not UNSET:
            field_dict["tubebeversion"] = tubebeversion
        if tubebeschemaversion is not UNSET:
            field_dict["tubebeschemaversion"] = tubebeschemaversion
        if tubebecorrelationid is not UNSET:
            field_dict["tubebecorrelationid"] = tubebecorrelationid
        if tubebetradeid is not UNSET:
            field_dict["tubebetradeid"] = tubebetradeid
        if tubebedocnumber is not UNSET:
            field_dict["tubebedocnumber"] = tubebedocnumber

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.event_data import EventData

        d = dict(src_dict)
        specversion = cast(Literal["1.0"], d.pop("specversion"))
        if specversion != "1.0":
            raise ValueError(f"specversion must match const '1.0', got '{specversion}'")

        id = d.pop("id")

        source = d.pop("source")

        type_ = d.pop("type")

        subject = d.pop("subject")

        time = datetime.datetime.fromisoformat(d.pop("time"))

        datacontenttype = cast(Literal["application/json"], d.pop("datacontenttype"))
        if datacontenttype != "application/json":
            raise ValueError(
                f"datacontenttype must match const 'application/json', got '{datacontenttype}'"
            )

        tubebeorg = d.pop("tubebeorg")

        tubebeenv = check_event_tubebeenv(d.pop("tubebeenv"))

        data = EventData.from_dict(d.pop("data"))

        dataschema = d.pop("dataschema", UNSET)

        tubebeversion = d.pop("tubebeversion", UNSET)

        tubebeschemaversion = d.pop("tubebeschemaversion", UNSET)

        tubebecorrelationid = d.pop("tubebecorrelationid", UNSET)

        tubebetradeid = d.pop("tubebetradeid", UNSET)

        tubebedocnumber = d.pop("tubebedocnumber", UNSET)

        event = cls(
            specversion=specversion,
            id=id,
            source=source,
            type_=type_,
            subject=subject,
            time=time,
            datacontenttype=datacontenttype,
            tubebeorg=tubebeorg,
            tubebeenv=tubebeenv,
            data=data,
            dataschema=dataschema,
            tubebeversion=tubebeversion,
            tubebeschemaversion=tubebeschemaversion,
            tubebecorrelationid=tubebecorrelationid,
            tubebetradeid=tubebetradeid,
            tubebedocnumber=tubebedocnumber,
        )

        event.additional_properties = d
        return event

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
