# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.money import Money


T = TypeVar("T", bound="RfiAmount")


@_attrs_define
class RfiAmount:
    """Money for a typical month and the busiest month, as Money (never a JSON number), KES."""

    typical: Money | Unset = UNSET
    """ A monetary amount. `amount` is a decimal string, never a float. """
    busiest: Money | Unset = UNSET
    """ A monetary amount. `amount` is a decimal string, never a float. """

    def to_dict(self) -> dict[str, Any]:
        typical: dict[str, Any] | Unset = UNSET
        if not isinstance(self.typical, Unset):
            typical = self.typical.to_dict()

        busiest: dict[str, Any] | Unset = UNSET
        if not isinstance(self.busiest, Unset):
            busiest = self.busiest.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if typical is not UNSET:
            field_dict["typical"] = typical
        if busiest is not UNSET:
            field_dict["busiest"] = busiest

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.money import Money

        d = dict(src_dict)
        _typical = d.pop("typical", UNSET)
        typical: Money | Unset
        if isinstance(_typical, Unset):
            typical = UNSET
        else:
            typical = Money.from_dict(_typical)

        _busiest = d.pop("busiest", UNSET)
        busiest: Money | Unset
        if isinstance(_busiest, Unset):
            busiest = UNSET
        else:
            busiest = Money.from_dict(_busiest)

        rfi_amount = cls(
            typical=typical,
            busiest=busiest,
        )

        return rfi_amount
