# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.decommissioning_create_reason import (
    DecommissioningCreateReason,
    check_decommissioning_create_reason,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="DecommissioningCreate")


@_attrs_define
class DecommissioningCreate:
    gtin: str
    """ A GTIN your organisation serialises. """
    serials: list[str]
    reason: DecommissioningCreateReason
    operation_id: str
    note: str | Unset = UNSET
    occurred_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        gtin = self.gtin

        serials = self.serials

        reason: str = self.reason

        operation_id = self.operation_id

        note = self.note

        occurred_at: str | Unset = UNSET
        if not isinstance(self.occurred_at, Unset):
            occurred_at = self.occurred_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "gtin": gtin,
                "serials": serials,
                "reason": reason,
                "operation_id": operation_id,
            }
        )
        if note is not UNSET:
            field_dict["note"] = note
        if occurred_at is not UNSET:
            field_dict["occurred_at"] = occurred_at

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        gtin = d.pop("gtin")

        serials = cast(list[str], d.pop("serials"))

        reason = check_decommissioning_create_reason(d.pop("reason"))

        operation_id = d.pop("operation_id")

        note = d.pop("note", UNSET)

        _occurred_at = d.pop("occurred_at", UNSET)
        occurred_at: datetime.datetime | Unset
        if isinstance(_occurred_at, Unset):
            occurred_at = UNSET
        else:
            occurred_at = datetime.datetime.fromisoformat(_occurred_at)

        decommissioning_create = cls(
            gtin=gtin,
            serials=serials,
            reason=reason,
            operation_id=operation_id,
            note=note,
            occurred_at=occurred_at,
        )

        decommissioning_create.additional_properties = d
        return decommissioning_create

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
