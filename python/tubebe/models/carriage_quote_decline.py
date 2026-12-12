# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.carriage_quote_decline_reason import (
    CarriageQuoteDeclineReason,
    check_carriage_quote_decline_reason,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="CarriageQuoteDecline")


@_attrs_define
class CarriageQuoteDecline:
    reason_code: CarriageQuoteDeclineReason | Unset = UNSET
    """ The shipper's reason for declining. Clients must tolerate new values. """

    def to_dict(self) -> dict[str, Any]:
        reason_code: str | Unset = UNSET
        if not isinstance(self.reason_code, Unset):
            reason_code = self.reason_code

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if reason_code is not UNSET:
            field_dict["reason_code"] = reason_code

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        _reason_code = d.pop("reason_code", UNSET)
        reason_code: CarriageQuoteDeclineReason | Unset
        if isinstance(_reason_code, Unset):
            reason_code = UNSET
        else:
            reason_code = check_carriage_quote_decline_reason(_reason_code)

        carriage_quote_decline = cls(
            reason_code=reason_code,
        )

        return carriage_quote_decline
