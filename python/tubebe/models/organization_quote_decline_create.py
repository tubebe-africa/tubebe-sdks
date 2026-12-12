# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="OrganizationQuoteDeclineCreate")


@_attrs_define
class OrganizationQuoteDeclineCreate:
    decline_reason: str | Unset = UNSET
    """ Optional: why, in your own words. Recorded with the decline for Tubebe staff; never audited. """

    def to_dict(self) -> dict[str, Any]:
        decline_reason = self.decline_reason

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if decline_reason is not UNSET:
            field_dict["decline_reason"] = decline_reason

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        decline_reason = d.pop("decline_reason", UNSET)

        organization_quote_decline_create = cls(
            decline_reason=decline_reason,
        )

        return organization_quote_decline_create
