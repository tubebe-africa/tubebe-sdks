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

from ..models.biz_step import BizStep, check_biz_step
from ..models.disposition import Disposition, check_disposition
from ..models.trace_event_action import TraceEventAction, check_trace_event_action
from ..models.trace_event_correction_reason_type_1 import (
    TraceEventCorrectionReasonType1,
    check_trace_event_correction_reason_type_1,
)
from ..models.trace_event_correction_reason_type_2_type_1 import (
    TraceEventCorrectionReasonType2Type1,
    check_trace_event_correction_reason_type_2_type_1,
)
from ..models.trace_event_correction_reason_type_3_type_1 import (
    TraceEventCorrectionReasonType3Type1,
    check_trace_event_correction_reason_type_3_type_1,
)
from ..models.trace_event_event_type import (
    TraceEventEventType,
    check_trace_event_event_type,
)
from ..models.trace_event_source import TraceEventSource, check_trace_event_source
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.custodian import Custodian
    from ..models.lot_quantity import LotQuantity


T = TypeVar("T", bound="TraceEvent")


@_attrs_define
class TraceEvent:
    """A stored trace event (GS1 EPCIS 2.0 dimensions); append-only, a correction is a new event naming the one it
    corrects.

    """

    id: str
    object_: Literal["trace_event"]
    event_type: TraceEventEventType
    action: TraceEventAction
    biz_step: BizStep
    """ CBV 2.0 business steps. shipping and stocking (ADR-EXP-02) are recorded only as a consignment's onward
    events, while trace_onward_legs_enabled is on: stocking with sellable_accessible is "on shelf". """
    event_time: datetime.datetime
    time_zone_offset: str
    recorded_at: datetime.datetime
    lots: list[LotQuantity]
    source: TraceEventSource
    consignment_id: None | str | Unset = UNSET
    disposition: Disposition | None | Unset = UNSET
    location_id: None | str | Unset = UNSET
    origin_id: None | str | Unset = UNSET
    port: None | str | Unset = UNSET
    device_id: None | str | Unset = UNSET
    sscc: None | str | Unset = UNSET
    custodian: Custodian | None | Unset = UNSET
    corrects_event_id: None | str | Unset = UNSET
    correction_reason: (
        None
        | TraceEventCorrectionReasonType1
        | TraceEventCorrectionReasonType2Type1
        | TraceEventCorrectionReasonType3Type1
        | Unset
    ) = UNSET
    note: None | str | Unset = UNSET
    onward: bool | Unset = UNSET
    """ Recorded on the consignment after the buyer's receipt closed it (ADR-EXP-02: onward distribution, a
    distribution centre's or store's receipt, on shelf). Shown in the owner's trace and EPCIS only, never in a
    shared view. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.custodian import Custodian

        id = self.id

        object_ = self.object_

        event_type: str = self.event_type

        action: str = self.action

        biz_step: str = self.biz_step

        event_time = self.event_time.isoformat()

        time_zone_offset = self.time_zone_offset

        recorded_at = self.recorded_at.isoformat()

        lots = []
        for lots_item_data in self.lots:
            lots_item = lots_item_data.to_dict()
            lots.append(lots_item)

        source: str = self.source

        consignment_id: None | str | Unset
        if isinstance(self.consignment_id, Unset):
            consignment_id = UNSET
        else:
            consignment_id = self.consignment_id

        disposition: None | str | Unset
        if isinstance(self.disposition, Unset):
            disposition = UNSET
        elif isinstance(self.disposition, str):
            disposition = self.disposition
        else:
            disposition = self.disposition

        location_id: None | str | Unset
        if isinstance(self.location_id, Unset):
            location_id = UNSET
        else:
            location_id = self.location_id

        origin_id: None | str | Unset
        if isinstance(self.origin_id, Unset):
            origin_id = UNSET
        else:
            origin_id = self.origin_id

        port: None | str | Unset
        if isinstance(self.port, Unset):
            port = UNSET
        else:
            port = self.port

        device_id: None | str | Unset
        if isinstance(self.device_id, Unset):
            device_id = UNSET
        else:
            device_id = self.device_id

        sscc: None | str | Unset
        if isinstance(self.sscc, Unset):
            sscc = UNSET
        else:
            sscc = self.sscc

        custodian: dict[str, Any] | None | Unset
        if isinstance(self.custodian, Unset):
            custodian = UNSET
        elif isinstance(self.custodian, Custodian):
            custodian = self.custodian.to_dict()
        else:
            custodian = self.custodian

        corrects_event_id: None | str | Unset
        if isinstance(self.corrects_event_id, Unset):
            corrects_event_id = UNSET
        else:
            corrects_event_id = self.corrects_event_id

        correction_reason: None | str | Unset
        if isinstance(self.correction_reason, Unset):
            correction_reason = UNSET
        elif (
            isinstance(self.correction_reason, str)
            or isinstance(self.correction_reason, str)
            or isinstance(self.correction_reason, str)
        ):
            correction_reason = self.correction_reason
        else:
            correction_reason = self.correction_reason

        note: None | str | Unset
        if isinstance(self.note, Unset):
            note = UNSET
        else:
            note = self.note

        onward = self.onward

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "object": object_,
                "event_type": event_type,
                "action": action,
                "biz_step": biz_step,
                "event_time": event_time,
                "time_zone_offset": time_zone_offset,
                "recorded_at": recorded_at,
                "lots": lots,
                "source": source,
            }
        )
        if consignment_id is not UNSET:
            field_dict["consignment_id"] = consignment_id
        if disposition is not UNSET:
            field_dict["disposition"] = disposition
        if location_id is not UNSET:
            field_dict["location_id"] = location_id
        if origin_id is not UNSET:
            field_dict["origin_id"] = origin_id
        if port is not UNSET:
            field_dict["port"] = port
        if device_id is not UNSET:
            field_dict["device_id"] = device_id
        if sscc is not UNSET:
            field_dict["sscc"] = sscc
        if custodian is not UNSET:
            field_dict["custodian"] = custodian
        if corrects_event_id is not UNSET:
            field_dict["corrects_event_id"] = corrects_event_id
        if correction_reason is not UNSET:
            field_dict["correction_reason"] = correction_reason
        if note is not UNSET:
            field_dict["note"] = note
        if onward is not UNSET:
            field_dict["onward"] = onward

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.custodian import Custodian
        from ..models.lot_quantity import LotQuantity

        d = dict(src_dict)
        id = d.pop("id")

        object_ = cast(Literal["trace_event"], d.pop("object"))
        if object_ != "trace_event":
            raise ValueError(f"object must match const 'trace_event', got '{object_}'")

        event_type = check_trace_event_event_type(d.pop("event_type"))

        action = check_trace_event_action(d.pop("action"))

        biz_step = check_biz_step(d.pop("biz_step"))

        event_time = datetime.datetime.fromisoformat(d.pop("event_time"))

        time_zone_offset = d.pop("time_zone_offset")

        recorded_at = datetime.datetime.fromisoformat(d.pop("recorded_at"))

        lots = []
        _lots = d.pop("lots")
        for lots_item_data in _lots:
            lots_item = LotQuantity.from_dict(lots_item_data)

            lots.append(lots_item)

        source = check_trace_event_source(d.pop("source"))

        def _parse_consignment_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        consignment_id = _parse_consignment_id(d.pop("consignment_id", UNSET))

        def _parse_disposition(data: object) -> Disposition | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                disposition_type_0 = check_disposition(data)

                return disposition_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Disposition | None | Unset, data)

        disposition = _parse_disposition(d.pop("disposition", UNSET))

        def _parse_location_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        location_id = _parse_location_id(d.pop("location_id", UNSET))

        def _parse_origin_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        origin_id = _parse_origin_id(d.pop("origin_id", UNSET))

        def _parse_port(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        port = _parse_port(d.pop("port", UNSET))

        def _parse_device_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        device_id = _parse_device_id(d.pop("device_id", UNSET))

        def _parse_sscc(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sscc = _parse_sscc(d.pop("sscc", UNSET))

        def _parse_custodian(data: object) -> Custodian | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                custodian_type_0 = Custodian.from_dict(data)

                return custodian_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Custodian | None | Unset, data)

        custodian = _parse_custodian(d.pop("custodian", UNSET))

        def _parse_corrects_event_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        corrects_event_id = _parse_corrects_event_id(d.pop("corrects_event_id", UNSET))

        def _parse_correction_reason(
            data: object,
        ) -> (
            None
            | TraceEventCorrectionReasonType1
            | TraceEventCorrectionReasonType2Type1
            | TraceEventCorrectionReasonType3Type1
            | Unset
        ):
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                correction_reason_type_1 = check_trace_event_correction_reason_type_1(
                    data
                )

                return correction_reason_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                correction_reason_type_2_type_1 = (
                    check_trace_event_correction_reason_type_2_type_1(data)
                )

                return correction_reason_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                correction_reason_type_3_type_1 = (
                    check_trace_event_correction_reason_type_3_type_1(data)
                )

                return correction_reason_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                None
                | TraceEventCorrectionReasonType1
                | TraceEventCorrectionReasonType2Type1
                | TraceEventCorrectionReasonType3Type1
                | Unset,
                data,
            )

        correction_reason = _parse_correction_reason(d.pop("correction_reason", UNSET))

        def _parse_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        note = _parse_note(d.pop("note", UNSET))

        onward = d.pop("onward", UNSET)

        trace_event = cls(
            id=id,
            object_=object_,
            event_type=event_type,
            action=action,
            biz_step=biz_step,
            event_time=event_time,
            time_zone_offset=time_zone_offset,
            recorded_at=recorded_at,
            lots=lots,
            source=source,
            consignment_id=consignment_id,
            disposition=disposition,
            location_id=location_id,
            origin_id=origin_id,
            port=port,
            device_id=device_id,
            sscc=sscc,
            custodian=custodian,
            corrects_event_id=corrects_event_id,
            correction_reason=correction_reason,
            note=note,
            onward=onward,
        )

        trace_event.additional_properties = d
        return trace_event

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
