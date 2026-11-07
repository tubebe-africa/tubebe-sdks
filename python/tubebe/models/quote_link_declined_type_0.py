# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="QuoteLinkDeclinedType0")


@_attrs_define
class QuoteLinkDeclinedType0:
    """null until declined (DS-317)."""

    declined_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        declined_at: str | Unset = UNSET
        if not isinstance(self.declined_at, Unset):
            declined_at = self.declined_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if declined_at is not UNSET:
            field_dict["declined_at"] = declined_at

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        _declined_at = d.pop("declined_at", UNSET)
        declined_at: datetime.datetime | Unset
        if isinstance(_declined_at, Unset):
            declined_at = UNSET
        else:
            declined_at = datetime.datetime.fromisoformat(_declined_at)

        quote_link_declined_type_0 = cls(
            declined_at=declined_at,
        )

        quote_link_declined_type_0.additional_properties = d
        return quote_link_declined_type_0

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
