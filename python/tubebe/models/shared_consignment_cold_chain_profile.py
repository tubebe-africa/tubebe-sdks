# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="SharedConsignmentColdChainProfile")


@_attrs_define
class SharedConsignmentColdChainProfile:
    id: str | Unset = UNSET
    name: str | Unset = UNSET
    min_celsius: str | Unset = UNSET
    max_celsius: str | Unset = UNSET
    max_excursion_minutes: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        min_celsius = self.min_celsius

        max_celsius = self.max_celsius

        max_excursion_minutes = self.max_excursion_minutes

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if min_celsius is not UNSET:
            field_dict["min_celsius"] = min_celsius
        if max_celsius is not UNSET:
            field_dict["max_celsius"] = max_celsius
        if max_excursion_minutes is not UNSET:
            field_dict["max_excursion_minutes"] = max_excursion_minutes

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        name = d.pop("name", UNSET)

        min_celsius = d.pop("min_celsius", UNSET)

        max_celsius = d.pop("max_celsius", UNSET)

        max_excursion_minutes = d.pop("max_excursion_minutes", UNSET)

        shared_consignment_cold_chain_profile = cls(
            id=id,
            name=name,
            min_celsius=min_celsius,
            max_celsius=max_celsius,
            max_excursion_minutes=max_excursion_minutes,
        )

        return shared_consignment_cold_chain_profile
