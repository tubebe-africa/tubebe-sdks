# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.rate_card_update_status import (
    RateCardUpdateStatus,
    check_rate_card_update_status,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="RateCardUpdate")


@_attrs_define
class RateCardUpdate:
    """The name and the status only; the rules change by a new version."""

    name: str | Unset = UNSET
    status: RateCardUpdateStatus | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if status is not UNSET:
            field_dict["status"] = status

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        name = d.pop("name", UNSET)

        _status = d.pop("status", UNSET)
        status: RateCardUpdateStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = check_rate_card_update_status(_status)

        rate_card_update = cls(
            name=name,
            status=status,
        )

        return rate_card_update
