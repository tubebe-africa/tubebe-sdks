# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import (
    TYPE_CHECKING,
    Any,
    Literal,
    TypeVar,
    cast,
)

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.connection_spending_cap_mode import (
    ConnectionSpendingCapMode,
    check_connection_spending_cap_mode,
)
from ..models.connection_spending_cap_state import (
    ConnectionSpendingCapState,
    check_connection_spending_cap_state,
)

if TYPE_CHECKING:
    from ..models.connection_spending_cap_history_item import (
        ConnectionSpendingCapHistoryItem,
    )
    from ..models.connection_spending_cap_rules import ConnectionSpendingCapRules
    from ..models.money import Money


T = TypeVar("T", bound="ConnectionSpendingCap")


@_attrs_define
class ConnectionSpendingCap:
    """Your organisation's monthly spending cap on its usage-driven Connect charge (the estimated API-call charge). A
    customer control, not a price. Alert only by default; in pause mode, once the cap is reached, new orders, products,
    stock movements and reservations sent through a connection are held (409 spending_cap_reached) until the cap is
    raised or removed, the mode is set back to alert, or the month ends. Reads, exports, sync records, exceptions,
    replays, connection management, your own application's calls, anything already under way and payments are never
    blocked.

    """

    object_: Literal["connection_spending_cap"]
    state: ConnectionSpendingCapState
    month: str
    """ YYYY-MM, East Africa Time. """
    amount: Money | None
    mode: ConnectionSpendingCapMode
    used: Money | None
    """ The estimated API-call charge of the month so far. """
    percent: int | None
    holding: bool
    estimate_status: None | str
    estimate_reason: None | str
    version: int | None
    set_by_member: None | str
    """ The admin member who set the version in force. """
    set_at: datetime.datetime | None
    rules: ConnectionSpendingCapRules
    history: list[ConnectionSpendingCapHistoryItem]
    """ Every version, newest first (at most 50). """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.money import Money

        object_ = self.object_

        state: str = self.state

        month = self.month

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

        estimate_status: None | str
        estimate_status = self.estimate_status

        estimate_reason: None | str
        estimate_reason = self.estimate_reason

        version: int | None
        version = self.version

        set_by_member: None | str
        set_by_member = self.set_by_member

        set_at: None | str
        if isinstance(self.set_at, datetime.datetime):
            set_at = self.set_at.isoformat()
        else:
            set_at = self.set_at

        rules = self.rules.to_dict()

        history = []
        for history_item_data in self.history:
            history_item = history_item_data.to_dict()
            history.append(history_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "state": state,
                "month": month,
                "amount": amount,
                "mode": mode,
                "used": used,
                "percent": percent,
                "holding": holding,
                "estimate_status": estimate_status,
                "estimate_reason": estimate_reason,
                "version": version,
                "set_by_member": set_by_member,
                "set_at": set_at,
                "rules": rules,
                "history": history,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.connection_spending_cap_history_item import (
            ConnectionSpendingCapHistoryItem,
        )
        from ..models.connection_spending_cap_rules import (
            ConnectionSpendingCapRules,
        )
        from ..models.money import Money

        d = dict(src_dict)
        object_ = cast(Literal["connection_spending_cap"], d.pop("object"))
        if object_ != "connection_spending_cap":
            raise ValueError(
                f"object must match const 'connection_spending_cap', got '{object_}'"
            )

        state = check_connection_spending_cap_state(d.pop("state"))

        month = d.pop("month")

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

        mode = check_connection_spending_cap_mode(d.pop("mode"))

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

        def _parse_estimate_status(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        estimate_status = _parse_estimate_status(d.pop("estimate_status"))

        def _parse_estimate_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        estimate_reason = _parse_estimate_reason(d.pop("estimate_reason"))

        def _parse_version(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        version = _parse_version(d.pop("version"))

        def _parse_set_by_member(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        set_by_member = _parse_set_by_member(d.pop("set_by_member"))

        def _parse_set_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                set_at_type_0 = datetime.datetime.fromisoformat(data)

                return set_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        set_at = _parse_set_at(d.pop("set_at"))

        rules = ConnectionSpendingCapRules.from_dict(d.pop("rules"))

        history = []
        _history = d.pop("history")
        for history_item_data in _history:
            history_item = ConnectionSpendingCapHistoryItem.from_dict(history_item_data)

            history.append(history_item)

        connection_spending_cap = cls(
            object_=object_,
            state=state,
            month=month,
            amount=amount,
            mode=mode,
            used=used,
            percent=percent,
            holding=holding,
            estimate_status=estimate_status,
            estimate_reason=estimate_reason,
            version=version,
            set_by_member=set_by_member,
            set_at=set_at,
            rules=rules,
            history=history,
        )

        connection_spending_cap.additional_properties = d
        return connection_spending_cap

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
