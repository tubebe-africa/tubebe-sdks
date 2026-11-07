# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.order_promise_revision_by import (
    OrderPromiseRevisionBy,
    check_order_promise_revision_by,
)
from ..models.order_promise_revision_reason import (
    OrderPromiseRevisionReason,
    check_order_promise_revision_reason,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="OrderPromiseRevision")


@_attrs_define
class OrderPromiseRevision:
    """One revision of a promised delivery date after acceptance (POST /orders/{id}/promised-dates)."""

    at: datetime.datetime
    by: OrderPromiseRevisionBy
    """ The party role that revised it. """
    promised_delivery_date: datetime.date
    reason: OrderPromiseRevisionReason
    line_id: str | Unset = UNSET
    """ The line whose date changed; absent for the order's own promised_delivery_date. """
    previous: datetime.date | Unset = UNSET
    """ The date it replaced; absent when there was none. """
    note: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        at = self.at.isoformat()

        by: str = self.by

        promised_delivery_date = self.promised_delivery_date.isoformat()

        reason: str = self.reason

        line_id = self.line_id

        previous: str | Unset = UNSET
        if not isinstance(self.previous, Unset):
            previous = self.previous.isoformat()

        note = self.note

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "at": at,
                "by": by,
                "promised_delivery_date": promised_delivery_date,
                "reason": reason,
            }
        )
        if line_id is not UNSET:
            field_dict["line_id"] = line_id
        if previous is not UNSET:
            field_dict["previous"] = previous
        if note is not UNSET:
            field_dict["note"] = note

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        at = datetime.datetime.fromisoformat(d.pop("at"))

        by = check_order_promise_revision_by(d.pop("by"))

        promised_delivery_date = datetime.date.fromisoformat(
            d.pop("promised_delivery_date")
        )

        reason = check_order_promise_revision_reason(d.pop("reason"))

        line_id = d.pop("line_id", UNSET)

        _previous = d.pop("previous", UNSET)
        previous: datetime.date | Unset
        if isinstance(_previous, Unset):
            previous = UNSET
        else:
            previous = datetime.date.fromisoformat(_previous)

        note = d.pop("note", UNSET)

        order_promise_revision = cls(
            at=at,
            by=by,
            promised_delivery_date=promised_delivery_date,
            reason=reason,
            line_id=line_id,
            previous=previous,
            note=note,
        )

        order_promise_revision.additional_properties = d
        return order_promise_revision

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
