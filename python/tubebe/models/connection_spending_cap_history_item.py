# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.connection_spending_cap_history_item_mode import (
    ConnectionSpendingCapHistoryItemMode,
    check_connection_spending_cap_history_item_mode,
)

if TYPE_CHECKING:
    from ..models.money import Money


T = TypeVar("T", bound="ConnectionSpendingCapHistoryItem")


@_attrs_define
class ConnectionSpendingCapHistoryItem:
    version: int
    amount: Money | None
    mode: ConnectionSpendingCapHistoryItemMode
    set_by_member: str
    set_at: datetime.datetime
    reason: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.money import Money

        version = self.version

        amount: dict[str, Any] | None
        if isinstance(self.amount, Money):
            amount = self.amount.to_dict()
        else:
            amount = self.amount

        mode: str = self.mode

        set_by_member = self.set_by_member

        set_at = self.set_at.isoformat()

        reason: None | str
        reason = self.reason

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "version": version,
                "amount": amount,
                "mode": mode,
                "set_by_member": set_by_member,
                "set_at": set_at,
                "reason": reason,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.money import Money

        d = dict(src_dict)
        version = d.pop("version")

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

        mode = check_connection_spending_cap_history_item_mode(d.pop("mode"))

        set_by_member = d.pop("set_by_member")

        set_at = datetime.datetime.fromisoformat(d.pop("set_at"))

        def _parse_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        reason = _parse_reason(d.pop("reason"))

        connection_spending_cap_history_item = cls(
            version=version,
            amount=amount,
            mode=mode,
            set_by_member=set_by_member,
            set_at=set_at,
            reason=reason,
        )

        connection_spending_cap_history_item.additional_properties = d
        return connection_spending_cap_history_item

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
