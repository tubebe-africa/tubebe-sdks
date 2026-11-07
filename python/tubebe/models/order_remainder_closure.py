# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.order_remainder_closure_closed_by import (
    OrderRemainderClosureClosedBy,
    check_order_remainder_closure_closed_by,
)
from ..models.order_remainder_closure_reason import (
    OrderRemainderClosureReason,
    check_order_remainder_closure_reason,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="OrderRemainderClosure")


@_attrs_define
class OrderRemainderClosure:
    """Who closed the order's remainder, when and why (DS-280; POST /orders/{id}/close-remainder)."""

    closed_at: datetime.datetime
    closed_by: OrderRemainderClosureClosedBy
    """ The party role, never a person (as cancelled_by). """
    reason: OrderRemainderClosureReason
    note: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        closed_at = self.closed_at.isoformat()

        closed_by: str = self.closed_by

        reason: str = self.reason

        note = self.note

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "closed_at": closed_at,
                "closed_by": closed_by,
                "reason": reason,
            }
        )
        if note is not UNSET:
            field_dict["note"] = note

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        closed_at = datetime.datetime.fromisoformat(d.pop("closed_at"))

        closed_by = check_order_remainder_closure_closed_by(d.pop("closed_by"))

        reason = check_order_remainder_closure_reason(d.pop("reason"))

        note = d.pop("note", UNSET)

        order_remainder_closure = cls(
            closed_at=closed_at,
            closed_by=closed_by,
            reason=reason,
            note=note,
        )

        order_remainder_closure.additional_properties = d
        return order_remainder_closure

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
