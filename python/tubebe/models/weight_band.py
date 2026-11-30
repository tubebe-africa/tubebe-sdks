# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

if TYPE_CHECKING:
    from ..models.money import Money


T = TypeVar("T", bound="WeightBand")


@_attrs_define
class WeightBand:
    up_to_kg: str
    """ The band covers loads up to and including this weight, in kg. Bands strictly increase. """
    fee: Money
    """ A monetary amount. `amount` is a decimal string, never a float. """

    def to_dict(self) -> dict[str, Any]:
        up_to_kg = self.up_to_kg

        fee = self.fee.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "up_to_kg": up_to_kg,
                "fee": fee,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.money import Money

        d = dict(src_dict)
        up_to_kg = d.pop("up_to_kg")

        fee = Money.from_dict(d.pop("fee"))

        weight_band = cls(
            up_to_kg=up_to_kg,
            fee=fee,
        )

        return weight_band
