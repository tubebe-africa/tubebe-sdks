# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.shared_timeline_entry_source import (
    SharedTimelineEntrySource,
    check_shared_timeline_entry_source,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.shared_custodian import SharedCustodian
    from ..models.shared_lot_ref import SharedLotRef
    from ..models.shared_place import SharedPlace
    from ..models.shared_timeline_entry_alert import SharedTimelineEntryAlert


T = TypeVar("T", bound="SharedTimelineEntry")


@_attrs_define
class SharedTimelineEntry:
    id: str
    source: SharedTimelineEntrySource
    event_time: datetime.datetime
    event_type: str | Unset = UNSET
    action: str | Unset = UNSET
    biz_step: str | Unset = UNSET
    disposition: str | Unset = UNSET
    time_zone_offset: str | Unset = UNSET
    recorded_at: datetime.datetime | Unset = UNSET
    place: SharedPlace | Unset = UNSET
    destination: SharedPlace | Unset = UNSET
    lots: list[SharedLotRef] | Unset = UNSET
    inputs: list[SharedLotRef] | Unset = UNSET
    outputs: list[SharedLotRef] | Unset = UNSET
    sscc: str | Unset = UNSET
    device_id: str | Unset = UNSET
    shipment_id: str | Unset = UNSET
    leg: str | Unset = UNSET
    delivery_status: str | Unset = UNSET
    delivery_code_verified: bool | Unset = UNSET
    custodian: SharedCustodian | Unset = UNSET
    corrects_event_id: str | Unset = UNSET
    correction_reason: str | Unset = UNSET
    summary: str | Unset = UNSET
    risk_transfer: bool | Unset = UNSET
    """ The event at which risk passes under the Incoterm (see the trace's risk_transfer). """
    alert: SharedTimelineEntryAlert | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        source: str = self.source

        event_time = self.event_time.isoformat()

        event_type = self.event_type

        action = self.action

        biz_step = self.biz_step

        disposition = self.disposition

        time_zone_offset = self.time_zone_offset

        recorded_at: str | Unset = UNSET
        if not isinstance(self.recorded_at, Unset):
            recorded_at = self.recorded_at.isoformat()

        place: dict[str, Any] | Unset = UNSET
        if not isinstance(self.place, Unset):
            place = self.place.to_dict()

        destination: dict[str, Any] | Unset = UNSET
        if not isinstance(self.destination, Unset):
            destination = self.destination.to_dict()

        lots: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.lots, Unset):
            lots = []
            for lots_item_data in self.lots:
                lots_item = lots_item_data.to_dict()
                lots.append(lots_item)

        inputs: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.inputs, Unset):
            inputs = []
            for inputs_item_data in self.inputs:
                inputs_item = inputs_item_data.to_dict()
                inputs.append(inputs_item)

        outputs: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.outputs, Unset):
            outputs = []
            for outputs_item_data in self.outputs:
                outputs_item = outputs_item_data.to_dict()
                outputs.append(outputs_item)

        sscc = self.sscc

        device_id = self.device_id

        shipment_id = self.shipment_id

        leg = self.leg

        delivery_status = self.delivery_status

        delivery_code_verified = self.delivery_code_verified

        custodian: dict[str, Any] | Unset = UNSET
        if not isinstance(self.custodian, Unset):
            custodian = self.custodian.to_dict()

        corrects_event_id = self.corrects_event_id

        correction_reason = self.correction_reason

        summary = self.summary

        risk_transfer = self.risk_transfer

        alert: dict[str, Any] | Unset = UNSET
        if not isinstance(self.alert, Unset):
            alert = self.alert.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "source": source,
                "event_time": event_time,
            }
        )
        if event_type is not UNSET:
            field_dict["event_type"] = event_type
        if action is not UNSET:
            field_dict["action"] = action
        if biz_step is not UNSET:
            field_dict["biz_step"] = biz_step
        if disposition is not UNSET:
            field_dict["disposition"] = disposition
        if time_zone_offset is not UNSET:
            field_dict["time_zone_offset"] = time_zone_offset
        if recorded_at is not UNSET:
            field_dict["recorded_at"] = recorded_at
        if place is not UNSET:
            field_dict["place"] = place
        if destination is not UNSET:
            field_dict["destination"] = destination
        if lots is not UNSET:
            field_dict["lots"] = lots
        if inputs is not UNSET:
            field_dict["inputs"] = inputs
        if outputs is not UNSET:
            field_dict["outputs"] = outputs
        if sscc is not UNSET:
            field_dict["sscc"] = sscc
        if device_id is not UNSET:
            field_dict["device_id"] = device_id
        if shipment_id is not UNSET:
            field_dict["shipment_id"] = shipment_id
        if leg is not UNSET:
            field_dict["leg"] = leg
        if delivery_status is not UNSET:
            field_dict["delivery_status"] = delivery_status
        if delivery_code_verified is not UNSET:
            field_dict["delivery_code_verified"] = delivery_code_verified
        if custodian is not UNSET:
            field_dict["custodian"] = custodian
        if corrects_event_id is not UNSET:
            field_dict["corrects_event_id"] = corrects_event_id
        if correction_reason is not UNSET:
            field_dict["correction_reason"] = correction_reason
        if summary is not UNSET:
            field_dict["summary"] = summary
        if risk_transfer is not UNSET:
            field_dict["risk_transfer"] = risk_transfer
        if alert is not UNSET:
            field_dict["alert"] = alert

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.shared_custodian import SharedCustodian
        from ..models.shared_lot_ref import SharedLotRef
        from ..models.shared_place import SharedPlace
        from ..models.shared_timeline_entry_alert import (
            SharedTimelineEntryAlert,
        )

        d = dict(src_dict)
        id = d.pop("id")

        source = check_shared_timeline_entry_source(d.pop("source"))

        event_time = datetime.datetime.fromisoformat(d.pop("event_time"))

        event_type = d.pop("event_type", UNSET)

        action = d.pop("action", UNSET)

        biz_step = d.pop("biz_step", UNSET)

        disposition = d.pop("disposition", UNSET)

        time_zone_offset = d.pop("time_zone_offset", UNSET)

        _recorded_at = d.pop("recorded_at", UNSET)
        recorded_at: datetime.datetime | Unset
        if isinstance(_recorded_at, Unset):
            recorded_at = UNSET
        else:
            recorded_at = datetime.datetime.fromisoformat(_recorded_at)

        _place = d.pop("place", UNSET)
        place: SharedPlace | Unset
        if isinstance(_place, Unset):
            place = UNSET
        else:
            place = SharedPlace.from_dict(_place)

        _destination = d.pop("destination", UNSET)
        destination: SharedPlace | Unset
        if isinstance(_destination, Unset):
            destination = UNSET
        else:
            destination = SharedPlace.from_dict(_destination)

        _lots = d.pop("lots", UNSET)
        lots: list[SharedLotRef] | Unset = UNSET
        if _lots is not UNSET:
            lots = []
            for lots_item_data in _lots:
                lots_item = SharedLotRef.from_dict(lots_item_data)

                lots.append(lots_item)

        _inputs = d.pop("inputs", UNSET)
        inputs: list[SharedLotRef] | Unset = UNSET
        if _inputs is not UNSET:
            inputs = []
            for inputs_item_data in _inputs:
                inputs_item = SharedLotRef.from_dict(inputs_item_data)

                inputs.append(inputs_item)

        _outputs = d.pop("outputs", UNSET)
        outputs: list[SharedLotRef] | Unset = UNSET
        if _outputs is not UNSET:
            outputs = []
            for outputs_item_data in _outputs:
                outputs_item = SharedLotRef.from_dict(outputs_item_data)

                outputs.append(outputs_item)

        sscc = d.pop("sscc", UNSET)

        device_id = d.pop("device_id", UNSET)

        shipment_id = d.pop("shipment_id", UNSET)

        leg = d.pop("leg", UNSET)

        delivery_status = d.pop("delivery_status", UNSET)

        delivery_code_verified = d.pop("delivery_code_verified", UNSET)

        _custodian = d.pop("custodian", UNSET)
        custodian: SharedCustodian | Unset
        if isinstance(_custodian, Unset):
            custodian = UNSET
        else:
            custodian = SharedCustodian.from_dict(_custodian)

        corrects_event_id = d.pop("corrects_event_id", UNSET)

        correction_reason = d.pop("correction_reason", UNSET)

        summary = d.pop("summary", UNSET)

        risk_transfer = d.pop("risk_transfer", UNSET)

        _alert = d.pop("alert", UNSET)
        alert: SharedTimelineEntryAlert | Unset
        if isinstance(_alert, Unset):
            alert = UNSET
        else:
            alert = SharedTimelineEntryAlert.from_dict(_alert)

        shared_timeline_entry = cls(
            id=id,
            source=source,
            event_time=event_time,
            event_type=event_type,
            action=action,
            biz_step=biz_step,
            disposition=disposition,
            time_zone_offset=time_zone_offset,
            recorded_at=recorded_at,
            place=place,
            destination=destination,
            lots=lots,
            inputs=inputs,
            outputs=outputs,
            sscc=sscc,
            device_id=device_id,
            shipment_id=shipment_id,
            leg=leg,
            delivery_status=delivery_status,
            delivery_code_verified=delivery_code_verified,
            custodian=custodian,
            corrects_event_id=corrects_event_id,
            correction_reason=correction_reason,
            summary=summary,
            risk_transfer=risk_transfer,
            alert=alert,
        )

        return shared_timeline_entry
