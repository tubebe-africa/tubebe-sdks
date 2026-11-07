# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="QuoteDeclineCreate")


@_attrs_define
class QuoteDeclineCreate:
    decline_reason: str | Unset = UNSET
    """ Optional: why, in the contact's own words. Recorded with the decline for Tubebe staff; never audited. """
    token: str | Unset = UNSET
    """ The link's token, when not sent in the Authorization header. """

    def to_dict(self) -> dict[str, Any]:
        decline_reason = self.decline_reason

        token = self.token

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if decline_reason is not UNSET:
            field_dict["decline_reason"] = decline_reason
        if token is not UNSET:
            field_dict["token"] = token

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        decline_reason = d.pop("decline_reason", UNSET)

        token = d.pop("token", UNSET)

        quote_decline_create = cls(
            decline_reason=decline_reason,
            token=token,
        )

        return quote_decline_create
