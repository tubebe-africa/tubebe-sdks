# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.rounding_increment import RoundingIncrement, check_rounding_increment
from ..models.rounding_mode import RoundingMode, check_rounding_mode

T = TypeVar("T", bound="Rounding")


@_attrs_define
class Rounding:
    """The subtotal (before VAT) is rounded to a multiple of the increment, in KES."""

    increment: RoundingIncrement
    mode: RoundingMode

    def to_dict(self) -> dict[str, Any]:
        increment: str = self.increment

        mode: str = self.mode

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "increment": increment,
                "mode": mode,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        increment = check_rounding_increment(d.pop("increment"))

        mode = check_rounding_mode(d.pop("mode"))

        rounding = cls(
            increment=increment,
            mode=mode,
        )

        return rounding
