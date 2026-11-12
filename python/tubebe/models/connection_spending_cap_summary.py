# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.connection_spending_cap_summary_mode import (
    ConnectionSpendingCapSummaryMode,
    check_connection_spending_cap_summary_mode,
)
from ..models.connection_spending_cap_summary_state import (
    ConnectionSpendingCapSummaryState,
    check_connection_spending_cap_summary_state,
)

if TYPE_CHECKING:
    from ..models.money import Money


T = TypeVar("T", bound="ConnectionSpendingCapSummary")


@_attrs_define
class ConnectionSpendingCapSummary:
    state: ConnectionSpendingCapSummaryState
    """ warning: 80% or more of the cap; reached: 100% or more; unknown: no estimate to compare (never pauses). """
    amount: Money | None
    mode: ConnectionSpendingCapSummaryMode
    used: Money | None
    percent: int | None
    holding: bool
    """ New connector writes are held now (pause mode, cap reached). """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.money import Money

        state: str = self.state

        amount: dict[str, Any] | None
        if isinstance(self.amount, Money):
            amount = self.amount.to_dict()
        else:
            amount = self.amount

        mode: str = self.mode

        used: dict[str, Any] | None
        if isinstance(self.used, Money):
            used = self.used.to_dict()
        else:
            used = self.used

        percent: int | None
        percent = self.percent

        holding = self.holding

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "state": state,
                "amount": amount,
                "mode": mode,
                "used": used,
                "percent": percent,
                "holding": holding,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.money import Money

        d = dict(src_dict)
        state = check_connection_spending_cap_summary_state(d.pop("state"))

        def _parse_amount(data: object) -> Money | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                amount_type_0 = Money.from_dict(data)

                return amount_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Money | None, data)

        amount = _parse_amount(d.pop("amount"))

        mode = check_connection_spending_cap_summary_mode(d.pop("mode"))

        def _parse_used(data: object) -> Money | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                used_type_0 = Money.from_dict(data)

                return used_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Money | None, data)

        used = _parse_used(d.pop("used"))

        def _parse_percent(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        percent = _parse_percent(d.pop("percent"))

        holding = d.pop("holding")

        connection_spending_cap_summary = cls(
            state=state,
            amount=amount,
            mode=mode,
            used=used,
            percent=percent,
            holding=holding,
        )

        connection_spending_cap_summary.additional_properties = d
        return connection_spending_cap_summary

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
