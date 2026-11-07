# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.consignment_event_create_action import (
    ConsignmentEventCreateAction,
    check_consignment_event_create_action,
)
from ..models.consignment_event_create_biz_step import (
    ConsignmentEventCreateBizStep,
    check_consignment_event_create_biz_step,
)
from ..models.consignment_event_create_correction_reason import (
    ConsignmentEventCreateCorrectionReason,
    check_consignment_event_create_correction_reason,
)
from ..models.disposition import Disposition, check_disposition
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.consignment_event_create_lots_item import (
        ConsignmentEventCreateLotsItem,
    )
    from ..models.custodian_input import CustodianInput


T = TypeVar("T", bound="ConsignmentEventCreate")


@_attrs_define
class ConsignmentEventCreate:
    """A port, airline or buyer step. departing moves a ready consignment in transit, arriving to arrived, receiving (the
    buyer's receipt) closes it. Without lots, the event is about every lot on the consignment. While
    trace_onward_legs_enabled is on (ADR-EXP-02), a closed consignment takes onward events (the importer's onward
    shipping, a distribution centre's or store's receiving, storing, stocking: on shelf), which change no status and are
    shown to the owner only; shipping, stocking, sellable_not_accessible and the custodians importer, distributor and
    retailer are accepted only then (422 unknown_value while the flag is off, 409 invalid_state before the receipt).

    """

    biz_step: ConsignmentEventCreateBizStep
    action: ConsignmentEventCreateAction | Unset = UNSET
    disposition: Disposition | Unset = UNSET
    """ CBV 2.0 dispositions. sellable_not_accessible (ADR-EXP-02) only on a consignment's onward events, while
    trace_onward_legs_enabled is on. """
    event_time: datetime.datetime | Unset = UNSET
    time_zone_offset: str | Unset = UNSET
    location_id: str | Unset = UNSET
    port: str | Unset = UNSET
    """ UN/LOCODE, e.g. KENBO (Jomo Kenyatta International Airport), KEMBA (Mombasa). """
    lots: list[ConsignmentEventCreateLotsItem] | Unset = UNSET
    sscc: str | Unset = UNSET
    custodian: CustodianInput | Unset = UNSET
    corrects_event_id: str | Unset = UNSET
    correction_reason: ConsignmentEventCreateCorrectionReason | Unset = UNSET
    note: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        biz_step: str = self.biz_step

        action: str | Unset = UNSET
        if not isinstance(self.action, Unset):
            action = self.action

        disposition: str | Unset = UNSET
        if not isinstance(self.disposition, Unset):
            disposition = self.disposition

        event_time: str | Unset = UNSET
        if not isinstance(self.event_time, Unset):
            event_time = self.event_time.isoformat()

        time_zone_offset = self.time_zone_offset

        location_id = self.location_id

        port = self.port

        lots: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.lots, Unset):
            lots = []
            for lots_item_data in self.lots:
                lots_item = lots_item_data.to_dict()
                lots.append(lots_item)

        sscc = self.sscc

        custodian: dict[str, Any] | Unset = UNSET
        if not isinstance(self.custodian, Unset):
            custodian = self.custodian.to_dict()

        corrects_event_id = self.corrects_event_id

        correction_reason: str | Unset = UNSET
        if not isinstance(self.correction_reason, Unset):
            correction_reason = self.correction_reason

        note = self.note

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "biz_step": biz_step,
            }
        )
        if action is not UNSET:
            field_dict["action"] = action
        if disposition is not UNSET:
            field_dict["disposition"] = disposition
        if event_time is not UNSET:
            field_dict["event_time"] = event_time
        if time_zone_offset is not UNSET:
            field_dict["time_zone_offset"] = time_zone_offset
        if location_id is not UNSET:
            field_dict["location_id"] = location_id
        if port is not UNSET:
            field_dict["port"] = port
        if lots is not UNSET:
            field_dict["lots"] = lots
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

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.consignment_event_create_lots_item import (
            ConsignmentEventCreateLotsItem,
        )
        from ..models.custodian_input import CustodianInput

        d = dict(src_dict)
        biz_step = check_consignment_event_create_biz_step(d.pop("biz_step"))

        _action = d.pop("action", UNSET)
        action: ConsignmentEventCreateAction | Unset
        if isinstance(_action, Unset):
            action = UNSET
        else:
            action = check_consignment_event_create_action(_action)

        _disposition = d.pop("disposition", UNSET)
        disposition: Disposition | Unset
        if isinstance(_disposition, Unset):
            disposition = UNSET
        else:
            disposition = check_disposition(_disposition)

        _event_time = d.pop("event_time", UNSET)
        event_time: datetime.datetime | Unset
        if isinstance(_event_time, Unset):
            event_time = UNSET
        else:
            event_time = datetime.datetime.fromisoformat(_event_time)

        time_zone_offset = d.pop("time_zone_offset", UNSET)

        location_id = d.pop("location_id", UNSET)

        port = d.pop("port", UNSET)

        _lots = d.pop("lots", UNSET)
        lots: list[ConsignmentEventCreateLotsItem] | Unset = UNSET
        if _lots is not UNSET:
            lots = []
            for lots_item_data in _lots:
                lots_item = ConsignmentEventCreateLotsItem.from_dict(lots_item_data)

                lots.append(lots_item)

        sscc = d.pop("sscc", UNSET)

        _custodian = d.pop("custodian", UNSET)
        custodian: CustodianInput | Unset
        if isinstance(_custodian, Unset):
            custodian = UNSET
        else:
            custodian = CustodianInput.from_dict(_custodian)

        corrects_event_id = d.pop("corrects_event_id", UNSET)

        _correction_reason = d.pop("correction_reason", UNSET)
        correction_reason: ConsignmentEventCreateCorrectionReason | Unset
        if isinstance(_correction_reason, Unset):
            correction_reason = UNSET
        else:
            correction_reason = check_consignment_event_create_correction_reason(
                _correction_reason
            )

        note = d.pop("note", UNSET)

        consignment_event_create = cls(
            biz_step=biz_step,
            action=action,
            disposition=disposition,
            event_time=event_time,
            time_zone_offset=time_zone_offset,
            location_id=location_id,
            port=port,
            lots=lots,
            sscc=sscc,
            custodian=custodian,
            corrects_event_id=corrects_event_id,
            correction_reason=correction_reason,
            note=note,
        )

        return consignment_event_create
