# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.connection_spending_cap_input_mode import (
    ConnectionSpendingCapInputMode,
    check_connection_spending_cap_input_mode,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.money import Money


T = TypeVar("T", bound="ConnectionSpendingCapInput")


@_attrs_define
class ConnectionSpendingCapInput:
    amount: Money | None
    """ The monthly cap in KES; null removes it. """
    mode: ConnectionSpendingCapInputMode | Unset = UNSET
    """ Default alert. pause needs an amount. """
    reason: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.money import Money

        amount: dict[str, Any] | None
        if isinstance(self.amount, Money):
            amount = self.amount.to_dict()
        else:
            amount = self.amount

        mode: str | Unset = UNSET
        if not isinstance(self.mode, Unset):
            mode = self.mode

        reason = self.reason

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "amount": amount,
            }
        )
        if mode is not UNSET:
            field_dict["mode"] = mode
        if reason is not UNSET:
            field_dict["reason"] = reason

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.money import Money

        d = dict(src_dict)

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

        _mode = d.pop("mode", UNSET)
        mode: ConnectionSpendingCapInputMode | Unset
        if isinstance(_mode, Unset):
            mode = UNSET
        else:
            mode = check_connection_spending_cap_input_mode(_mode)

        reason = d.pop("reason", UNSET)

        connection_spending_cap_input = cls(
            amount=amount,
            mode=mode,
            reason=reason,
        )

        return connection_spending_cap_input
