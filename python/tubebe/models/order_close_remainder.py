# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.order_close_remainder_reason import (
    OrderCloseRemainderReason,
    check_order_close_remainder_reason,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="OrderCloseRemainder")


@_attrs_define
class OrderCloseRemainder:
    reason: OrderCloseRemainderReason
    """ will_not_follow: the rest will not be supplied; buyer_request: the buyer no longer wants it. """
    note: str | Unset = UNSET
    """ Shown to both parties. """

    def to_dict(self) -> dict[str, Any]:
        reason: str = self.reason

        note = self.note

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "reason": reason,
            }
        )
        if note is not UNSET:
            field_dict["note"] = note

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        reason = check_order_close_remainder_reason(d.pop("reason"))

        note = d.pop("note", UNSET)

        order_close_remainder = cls(
            reason=reason,
            note=note,
        )

        return order_close_remainder
