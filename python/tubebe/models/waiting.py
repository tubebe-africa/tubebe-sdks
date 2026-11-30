# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

if TYPE_CHECKING:
    from ..models.money import Money


T = TypeVar("T", bound="Waiting")


@_attrs_define
class Waiting:
    """Waiting time is charged per started block after the free minutes."""

    free_minutes: int
    block_minutes: int
    block_fee: Money
    """ A monetary amount. `amount` is a decimal string, never a float. """

    def to_dict(self) -> dict[str, Any]:
        free_minutes = self.free_minutes

        block_minutes = self.block_minutes

        block_fee = self.block_fee.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "free_minutes": free_minutes,
                "block_minutes": block_minutes,
                "block_fee": block_fee,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.money import Money

        d = dict(src_dict)
        free_minutes = d.pop("free_minutes")

        block_minutes = d.pop("block_minutes")

        block_fee = Money.from_dict(d.pop("block_fee"))

        waiting = cls(
            free_minutes=free_minutes,
            block_minutes=block_minutes,
            block_fee=block_fee,
        )

        return waiting
