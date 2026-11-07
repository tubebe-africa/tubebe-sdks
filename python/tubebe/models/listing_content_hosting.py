# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="ListingContentHosting")


@_attrs_define
class ListingContentHosting:
    regions: list[str] | Unset = UNSET
    residency_note: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        regions: list[str] | Unset = UNSET
        if not isinstance(self.regions, Unset):
            regions = self.regions

        residency_note = self.residency_note

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if regions is not UNSET:
            field_dict["regions"] = regions
        if residency_note is not UNSET:
            field_dict["residency_note"] = residency_note

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        regions = cast(list[str], d.pop("regions", UNSET))

        residency_note = d.pop("residency_note", UNSET)

        listing_content_hosting = cls(
            regions=regions,
            residency_note=residency_note,
        )

        return listing_content_hosting
