# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

if TYPE_CHECKING:
    from ..models.counterparty_summary import CounterpartySummary
    from ..models.money import Money


T = TypeVar("T", bound="GrantTrade")


@_attrs_define
class GrantTrade:
    """A trade a grant lists, as its grantor sees it (a trade it is party to): the buyer's order number, the other party by
    name and the accepted goods value. The grantor's own view only; recipients see the trade summary package.

    """

    id: str
    order_id: str
    order_number: None | str
    """ The buyer's PO number; null when it gave none. """
    counterparty: CounterpartySummary | None
    """ The other party of the trade by name; null when its profile cannot be read. """
    value: Money | None
    """ Accepted goods value excluding tax; null while a line is unpriced. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.counterparty_summary import CounterpartySummary
        from ..models.money import Money

        id = self.id

        order_id = self.order_id

        order_number: None | str
        order_number = self.order_number

        counterparty: dict[str, Any] | None
        if isinstance(self.counterparty, CounterpartySummary):
            counterparty = self.counterparty.to_dict()
        else:
            counterparty = self.counterparty

        value: dict[str, Any] | None
        if isinstance(self.value, Money):
            value = self.value.to_dict()
        else:
            value = self.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "order_id": order_id,
                "order_number": order_number,
                "counterparty": counterparty,
                "value": value,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.counterparty_summary import CounterpartySummary
        from ..models.money import Money

        d = dict(src_dict)
        id = d.pop("id")

        order_id = d.pop("order_id")

        def _parse_order_number(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        order_number = _parse_order_number(d.pop("order_number"))

        def _parse_counterparty(data: object) -> CounterpartySummary | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                counterparty_type_0 = CounterpartySummary.from_dict(data)

                return counterparty_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CounterpartySummary | None, data)

        counterparty = _parse_counterparty(d.pop("counterparty"))

        def _parse_value(data: object) -> Money | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                value_type_0 = Money.from_dict(data)

                return value_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Money | None, data)

        value = _parse_value(d.pop("value"))

        grant_trade = cls(
            id=id,
            order_id=order_id,
            order_number=order_number,
            counterparty=counterparty,
            value=value,
        )

        grant_trade.additional_properties = d
        return grant_trade

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
