# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.evidence_tier import EvidenceTier, check_evidence_tier
from ..models.payment_status import PaymentStatus, check_payment_status
from ..models.payment_timeline_entry_kind import (
    PaymentTimelineEntryKind,
    check_payment_timeline_entry_kind,
)

if TYPE_CHECKING:
    from ..models.label import Label


T = TypeVar("T", bound="PaymentTimelineEntry")


@_attrs_define
class PaymentTimelineEntry:
    at: datetime.datetime
    kind: PaymentTimelineEntryKind
    status: None | PaymentStatus
    tier: EvidenceTier | None
    summary: Label
    """ User-facing text in English and Kiswahili (advised register """
    event_id: None | str
    correlation_id: None | str
    """ Server-generated (owner decision 2026-10-19), never a provider's or a caller's ID. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        at = self.at.isoformat()

        kind: str = self.kind

        status: None | str
        if isinstance(self.status, str):
            status = self.status
        else:
            status = self.status

        tier: None | str
        if isinstance(self.tier, str):
            tier = self.tier
        else:
            tier = self.tier

        summary = self.summary.to_dict()

        event_id: None | str
        event_id = self.event_id

        correlation_id: None | str
        correlation_id = self.correlation_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "at": at,
                "kind": kind,
                "status": status,
                "tier": tier,
                "summary": summary,
                "event_id": event_id,
                "correlation_id": correlation_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.label import Label

        d = dict(src_dict)
        at = datetime.datetime.fromisoformat(d.pop("at"))

        kind = check_payment_timeline_entry_kind(d.pop("kind"))

        def _parse_status(data: object) -> None | PaymentStatus:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                status_type_0 = check_payment_status(data)

                return status_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PaymentStatus, data)

        status = _parse_status(d.pop("status"))

        def _parse_tier(data: object) -> EvidenceTier | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                tier_type_0 = check_evidence_tier(data)

                return tier_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(EvidenceTier | None, data)

        tier = _parse_tier(d.pop("tier"))

        summary = Label.from_dict(d.pop("summary"))

        def _parse_event_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        event_id = _parse_event_id(d.pop("event_id"))

        def _parse_correlation_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        correlation_id = _parse_correlation_id(d.pop("correlation_id"))

        payment_timeline_entry = cls(
            at=at,
            kind=kind,
            status=status,
            tier=tier,
            summary=summary,
            event_id=event_id,
            correlation_id=correlation_id,
        )

        payment_timeline_entry.additional_properties = d
        return payment_timeline_entry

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
