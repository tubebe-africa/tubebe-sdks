# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.pricing_basis import PricingBasis, check_pricing_basis
from ..types import UNSET, Unset

T = TypeVar("T", bound="DirectoryListingPricing")


@_attrs_define
class DirectoryListingPricing:
    basis: PricingBasis
    note: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        basis: str = self.basis

        note = self.note

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "basis": basis,
            }
        )
        if note is not UNSET:
            field_dict["note"] = note

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        basis = check_pricing_basis(d.pop("basis"))

        note = d.pop("note", UNSET)

        directory_listing_pricing = cls(
            basis=basis,
            note=note,
        )

        return directory_listing_pricing
