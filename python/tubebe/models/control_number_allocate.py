# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="ControlNumberAllocate")


@_attrs_define
class ControlNumberAllocate:
    kind: str
    """ A sequence of the current profile. """
    count: int | Unset = UNSET
    """ How many numbers (default 1). """

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind

        count = self.count

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "kind": kind,
            }
        )
        if count is not UNSET:
            field_dict["count"] = count

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        kind = d.pop("kind")

        count = d.pop("count", UNSET)

        control_number_allocate = cls(
            kind=kind,
            count=count,
        )

        return control_number_allocate
