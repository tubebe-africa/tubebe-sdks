# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

if TYPE_CHECKING:
    from ..models.money import Money


T = TypeVar("T", bound="VolumeBand")


@_attrs_define
class VolumeBand:
    up_to_m3: str
    """ The band covers loads up to and including this volume, in m³. Bands strictly increase. """
    fee: Money
    """ A monetary amount. `amount` is a decimal string, never a float. """

    def to_dict(self) -> dict[str, Any]:
        up_to_m3 = self.up_to_m3

        fee = self.fee.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "up_to_m3": up_to_m3,
                "fee": fee,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.money import Money

        d = dict(src_dict)
        up_to_m3 = d.pop("up_to_m3")

        fee = Money.from_dict(d.pop("fee"))

        volume_band = cls(
            up_to_m3=up_to_m3,
            fee=fee,
        )

        return volume_band
