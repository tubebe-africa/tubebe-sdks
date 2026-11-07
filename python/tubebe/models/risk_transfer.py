# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.risk_transfer_at import RiskTransferAt, check_risk_transfer_at
from ..models.risk_transfer_rule import RiskTransferRule, check_risk_transfer_rule
from ..models.risk_transfer_status import RiskTransferStatus, check_risk_transfer_status
from ..types import UNSET, Unset

T = TypeVar("T", bound="RiskTransfer")


@_attrs_define
class RiskTransfer:
    """Where risk passes from the exporter to the buyer under the consignment's Incoterm (ICC Incoterms 2020), derived at
    read time from the Incoterm and the timeline, never entered: the timeline event that shows it carries risk_transfer
    true. Information only: it changes no custodian, owner, status or alert. pending until that event is recorded; steps
    (and at, a port of the consignment) say which events can show it.

    """

    rule: RiskTransferRule
    place: str
    status: RiskTransferStatus
    description: str
    steps: list[str]
    at: RiskTransferAt | Unset = UNSET
    event_id: str | Unset = UNSET
    event_time: datetime.datetime | Unset = UNSET
    biz_step: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        rule: str = self.rule

        place = self.place

        status: str = self.status

        description = self.description

        steps = self.steps

        at: str | Unset = UNSET
        if not isinstance(self.at, Unset):
            at = self.at

        event_id = self.event_id

        event_time: str | Unset = UNSET
        if not isinstance(self.event_time, Unset):
            event_time = self.event_time.isoformat()

        biz_step = self.biz_step

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "rule": rule,
                "place": place,
                "status": status,
                "description": description,
                "steps": steps,
            }
        )
        if at is not UNSET:
            field_dict["at"] = at
        if event_id is not UNSET:
            field_dict["event_id"] = event_id
        if event_time is not UNSET:
            field_dict["event_time"] = event_time
        if biz_step is not UNSET:
            field_dict["biz_step"] = biz_step

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        rule = check_risk_transfer_rule(d.pop("rule"))

        place = d.pop("place")

        status = check_risk_transfer_status(d.pop("status"))

        description = d.pop("description")

        steps = cast(list[str], d.pop("steps"))

        _at = d.pop("at", UNSET)
        at: RiskTransferAt | Unset
        if isinstance(_at, Unset):
            at = UNSET
        else:
            at = check_risk_transfer_at(_at)

        event_id = d.pop("event_id", UNSET)

        _event_time = d.pop("event_time", UNSET)
        event_time: datetime.datetime | Unset
        if isinstance(_event_time, Unset):
            event_time = UNSET
        else:
            event_time = datetime.datetime.fromisoformat(_event_time)

        biz_step = d.pop("biz_step", UNSET)

        risk_transfer = cls(
            rule=rule,
            place=place,
            status=status,
            description=description,
            steps=steps,
            at=at,
            event_id=event_id,
            event_time=event_time,
            biz_step=biz_step,
        )

        return risk_transfer
