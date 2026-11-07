# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.money import Money


T = TypeVar("T", bound="TradingTermsAutoAccept")


@_attrs_define
class TradingTermsAutoAccept:
    """Standing acceptance: an order that passes the terms, has every line priced and is at most max_order_value is
    accepted in full by the Order Orchestrator on your behalf (order.accepted, billed to you as any acceptance).
    Anything else waits for you, as an order always does. Money terms must share one currency, and orders under them
    must use it.

    """

    max_order_value: Money | None | Unset = UNSET
    """ Null: no limit. """
    reserve_from_location_id: None | str | Unset = UNSET
    """ One of your outlets: each line is reserved there before acceptance; without enough available stock the order
    is held for you. Needs Inventory (inventory:write). Shown to the supplier only. """

    def to_dict(self) -> dict[str, Any]:
        from ..models.money import Money

        max_order_value: dict[str, Any] | None | Unset
        if isinstance(self.max_order_value, Unset):
            max_order_value = UNSET
        elif isinstance(self.max_order_value, Money):
            max_order_value = self.max_order_value.to_dict()
        else:
            max_order_value = self.max_order_value

        reserve_from_location_id: None | str | Unset
        if isinstance(self.reserve_from_location_id, Unset):
            reserve_from_location_id = UNSET
        else:
            reserve_from_location_id = self.reserve_from_location_id

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if max_order_value is not UNSET:
            field_dict["max_order_value"] = max_order_value
        if reserve_from_location_id is not UNSET:
            field_dict["reserve_from_location_id"] = reserve_from_location_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.money import Money

        d = dict(src_dict)

        def _parse_max_order_value(data: object) -> Money | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                max_order_value_type_0 = Money.from_dict(data)

                return max_order_value_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Money | None | Unset, data)

        max_order_value = _parse_max_order_value(d.pop("max_order_value", UNSET))

        def _parse_reserve_from_location_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reserve_from_location_id = _parse_reserve_from_location_id(
            d.pop("reserve_from_location_id", UNSET)
        )

        trading_terms_auto_accept = cls(
            max_order_value=max_order_value,
            reserve_from_location_id=reserve_from_location_id,
        )

        return trading_terms_auto_accept
