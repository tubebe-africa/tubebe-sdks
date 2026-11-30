# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

if TYPE_CHECKING:
    from ..models.money import Money


T = TypeVar("T", bound="VolumeAbove")


@_attrs_define
class VolumeAbove:
    """A rate per m³ on the part of the load above the threshold (charged on top of the band fee, if any)."""

    threshold_m3: str
    per_m3: Money
    """ A monetary amount. `amount` is a decimal string, never a float. """

    def to_dict(self) -> dict[str, Any]:
        threshold_m3 = self.threshold_m3

        per_m3 = self.per_m3.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "threshold_m3": threshold_m3,
                "per_m3": per_m3,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.money import Money

        d = dict(src_dict)
        threshold_m3 = d.pop("threshold_m3")

        per_m3 = Money.from_dict(d.pop("per_m3"))

        volume_above = cls(
            threshold_m3=threshold_m3,
            per_m3=per_m3,
        )

        return volume_above
