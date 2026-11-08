# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

if TYPE_CHECKING:
    from ..models.stock_authority_opening_balances_balances_item import (
        StockAuthorityOpeningBalancesBalancesItem,
    )


T = TypeVar("T", bound="StockAuthorityOpeningBalances")


@_attrs_define
class StockAuthorityOpeningBalances:
    """Opening balances for a switch in progress, one per product (a later one for the same product replaces it)."""

    balances: list[StockAuthorityOpeningBalancesBalancesItem]

    def to_dict(self) -> dict[str, Any]:
        balances = []
        for balances_item_data in self.balances:
            balances_item = balances_item_data.to_dict()
            balances.append(balances_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "balances": balances,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.stock_authority_opening_balances_balances_item import (
            StockAuthorityOpeningBalancesBalancesItem,
        )

        d = dict(src_dict)
        balances = []
        _balances = d.pop("balances")
        for balances_item_data in _balances:
            balances_item = StockAuthorityOpeningBalancesBalancesItem.from_dict(
                balances_item_data
            )

            balances.append(balances_item)

        stock_authority_opening_balances = cls(
            balances=balances,
        )

        return stock_authority_opening_balances
