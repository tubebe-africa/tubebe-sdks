# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="RfiCount")


@_attrs_define
class RfiCount:
    """A whole number for a typical month and the busiest month (both to submit; busiest at least typical)."""

    typical: int | Unset = UNSET
    busiest: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        typical = self.typical

        busiest = self.busiest

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if typical is not UNSET:
            field_dict["typical"] = typical
        if busiest is not UNSET:
            field_dict["busiest"] = busiest

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        typical = d.pop("typical", UNSET)

        busiest = d.pop("busiest", UNSET)

        rfi_count = cls(
            typical=typical,
            busiest=busiest,
        )

        return rfi_count
