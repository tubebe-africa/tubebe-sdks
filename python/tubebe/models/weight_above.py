# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

if TYPE_CHECKING:
    from ..models.money import Money


T = TypeVar("T", bound="WeightAbove")


@_attrs_define
class WeightAbove:
    """A rate per kg on the part of the load above the threshold (charged on top of the band fee, if any)."""

    threshold_kg: str
    per_kg: Money
    """ A monetary amount. `amount` is a decimal string, never a float. """

    def to_dict(self) -> dict[str, Any]:
        threshold_kg = self.threshold_kg

        per_kg = self.per_kg.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "threshold_kg": threshold_kg,
                "per_kg": per_kg,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.money import Money

        d = dict(src_dict)
        threshold_kg = d.pop("threshold_kg")

        per_kg = Money.from_dict(d.pop("per_kg"))

        weight_above = cls(
            threshold_kg=threshold_kg,
            per_kg=per_kg,
        )

        return weight_above
