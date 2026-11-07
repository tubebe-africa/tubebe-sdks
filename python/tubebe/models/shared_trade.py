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

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.shared_delivery_summary import SharedDeliverySummary
    from ..models.shared_invoice_summary import SharedInvoiceSummary
    from ..models.shared_trade_summary import SharedTradeSummary
    from ..models.shared_under import SharedUnder


T = TypeVar("T", bound="SharedTrade")


@_attrs_define
class SharedTrade:
    """A shared trade bundle, read-only. Each read is logged and visible to the grantor."""

    object_: Literal["shared_trade"]
    shared_under: SharedUnder
    """ The grant a shared answer is given under. """
    as_of: datetime.datetime
    trade: SharedTradeSummary
    """ Trade summary (always shared). The trade's order number; the counterparty by registered business name and
    Trade Address only. """
    invoices: list[SharedInvoiceSummary] | Unset = UNSET
    """ With invoice_summary. """
    deliveries: list[SharedDeliverySummary] | Unset = UNSET
    """ With epod_summary. """

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_

        shared_under = self.shared_under.to_dict()

        as_of = self.as_of.isoformat()

        trade = self.trade.to_dict()

        invoices: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.invoices, Unset):
            invoices = []
            for invoices_item_data in self.invoices:
                invoices_item = invoices_item_data.to_dict()
                invoices.append(invoices_item)

        deliveries: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.deliveries, Unset):
            deliveries = []
            for deliveries_item_data in self.deliveries:
                deliveries_item = deliveries_item_data.to_dict()
                deliveries.append(deliveries_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "object": object_,
                "shared_under": shared_under,
                "as_of": as_of,
                "trade": trade,
            }
        )
        if invoices is not UNSET:
            field_dict["invoices"] = invoices
        if deliveries is not UNSET:
            field_dict["deliveries"] = deliveries

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.shared_delivery_summary import (
            SharedDeliverySummary,
        )
        from ..models.shared_invoice_summary import (
            SharedInvoiceSummary,
        )
        from ..models.shared_trade_summary import SharedTradeSummary
        from ..models.shared_under import SharedUnder

        d = dict(src_dict)
        object_ = cast(Literal["shared_trade"], d.pop("object"))
        if object_ != "shared_trade":
            raise ValueError(f"object must match const 'shared_trade', got '{object_}'")

        shared_under = SharedUnder.from_dict(d.pop("shared_under"))

        as_of = datetime.datetime.fromisoformat(d.pop("as_of"))

        trade = SharedTradeSummary.from_dict(d.pop("trade"))

        _invoices = d.pop("invoices", UNSET)
        invoices: list[SharedInvoiceSummary] | Unset = UNSET
        if _invoices is not UNSET:
            invoices = []
            for invoices_item_data in _invoices:
                invoices_item = SharedInvoiceSummary.from_dict(invoices_item_data)

                invoices.append(invoices_item)

        _deliveries = d.pop("deliveries", UNSET)
        deliveries: list[SharedDeliverySummary] | Unset = UNSET
        if _deliveries is not UNSET:
            deliveries = []
            for deliveries_item_data in _deliveries:
                deliveries_item = SharedDeliverySummary.from_dict(deliveries_item_data)

                deliveries.append(deliveries_item)

        shared_trade = cls(
            object_=object_,
            shared_under=shared_under,
            as_of=as_of,
            trade=trade,
            invoices=invoices,
            deliveries=deliveries,
        )

        return shared_trade
