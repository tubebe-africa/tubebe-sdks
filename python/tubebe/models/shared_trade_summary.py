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
from typing_extensions import Self

from ..models.shared_trade_summary_grantor_role import (
    SharedTradeSummaryGrantorRole,
    check_shared_trade_summary_grantor_role,
)
from ..models.shared_trade_summary_status import (
    SharedTradeSummaryStatus,
    check_shared_trade_summary_status,
)

if TYPE_CHECKING:
    from ..models.directory_party import DirectoryParty
    from ..models.money import Money


T = TypeVar("T", bound="SharedTradeSummary")


@_attrs_define
class SharedTradeSummary:
    """Trade summary (always shared). The trade's order number; the counterparty by registered business name and Trade
    Address only.

    """

    id: str
    object_: Literal["shared_trade_summary"]
    order_number: None | str
    """ The buyer's PO number of the trade's order (migration 0088), so a recipient can tell trades apart; null when
    the buyer gave none. """
    status: SharedTradeSummaryStatus
    established_at: datetime.datetime
    completed_at: datetime.datetime | None
    cancelled_at: datetime.datetime | None
    currency: str
    goods_value: Money | None
    """ Accepted goods value excluding tax; null while a line is unpriced. """
    grantor_role: SharedTradeSummaryGrantorRole
    counterparty: DirectoryParty
    """ An organisation as a shared view shows it: registered business name and Trade Address only (directory data).
    A sole trader's name is withheld (name_withheld true). """

    def to_dict(self) -> dict[str, Any]:
        from ..models.money import Money

        id = self.id

        object_ = self.object_

        order_number: None | str
        order_number = self.order_number

        status: str = self.status

        established_at = self.established_at.isoformat()

        completed_at: None | str
        if isinstance(self.completed_at, datetime.datetime):
            completed_at = self.completed_at.isoformat()
        else:
            completed_at = self.completed_at

        cancelled_at: None | str
        if isinstance(self.cancelled_at, datetime.datetime):
            cancelled_at = self.cancelled_at.isoformat()
        else:
            cancelled_at = self.cancelled_at

        currency = self.currency

        goods_value: dict[str, Any] | None
        if isinstance(self.goods_value, Money):
            goods_value = self.goods_value.to_dict()
        else:
            goods_value = self.goods_value

        grantor_role: str = self.grantor_role

        counterparty = self.counterparty.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "object": object_,
                "order_number": order_number,
                "status": status,
                "established_at": established_at,
                "completed_at": completed_at,
                "cancelled_at": cancelled_at,
                "currency": currency,
                "goods_value": goods_value,
                "grantor_role": grantor_role,
                "counterparty": counterparty,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.directory_party import DirectoryParty
        from ..models.money import Money

        d = dict(src_dict)
        id = d.pop("id")

        object_ = cast(Literal["shared_trade_summary"], d.pop("object"))
        if object_ != "shared_trade_summary":
            raise ValueError(
                f"object must match const 'shared_trade_summary', got '{object_}'"
            )

        def _parse_order_number(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        order_number = _parse_order_number(d.pop("order_number"))

        status = check_shared_trade_summary_status(d.pop("status"))

        established_at = datetime.datetime.fromisoformat(d.pop("established_at"))

        def _parse_completed_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                completed_at_type_0 = datetime.datetime.fromisoformat(data)

                return completed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        completed_at = _parse_completed_at(d.pop("completed_at"))

        def _parse_cancelled_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                cancelled_at_type_0 = datetime.datetime.fromisoformat(data)

                return cancelled_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        cancelled_at = _parse_cancelled_at(d.pop("cancelled_at"))

        currency = d.pop("currency")

        def _parse_goods_value(data: object) -> Money | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                goods_value_type_0 = Money.from_dict(data)

                return goods_value_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Money | None, data)

        goods_value = _parse_goods_value(d.pop("goods_value"))

        grantor_role = check_shared_trade_summary_grantor_role(d.pop("grantor_role"))

        counterparty = DirectoryParty.from_dict(d.pop("counterparty"))

        shared_trade_summary = cls(
            id=id,
            object_=object_,
            order_number=order_number,
            status=status,
            established_at=established_at,
            completed_at=completed_at,
            cancelled_at=cancelled_at,
            currency=currency,
            goods_value=goods_value,
            grantor_role=grantor_role,
            counterparty=counterparty,
        )

        return shared_trade_summary
