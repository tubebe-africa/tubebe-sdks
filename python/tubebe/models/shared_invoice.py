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

if TYPE_CHECKING:
    from ..models.shared_invoice_summary import SharedInvoiceSummary
    from ..models.shared_under import SharedUnder


T = TypeVar("T", bound="SharedInvoice")


@_attrs_define
class SharedInvoice:
    object_: Literal["shared_invoice"]
    shared_under: SharedUnder
    """ The grant a shared answer is given under. """
    as_of: datetime.datetime
    trade_ids: list[str]
    invoice: SharedInvoiceSummary
    """ Invoice summary: numbers, dates, totals, status and eTIMS validation. lines only with the opt-in
    invoice_lines package (unit prices, CA-4); payment only with payment_status. Shared only when every trade the
    invoice bills is covered by the grant. """

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_

        shared_under = self.shared_under.to_dict()

        as_of = self.as_of.isoformat()

        trade_ids = self.trade_ids

        invoice = self.invoice.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "object": object_,
                "shared_under": shared_under,
                "as_of": as_of,
                "trade_ids": trade_ids,
                "invoice": invoice,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.shared_invoice_summary import (
            SharedInvoiceSummary,
        )
        from ..models.shared_under import SharedUnder

        d = dict(src_dict)
        object_ = cast(Literal["shared_invoice"], d.pop("object"))
        if object_ != "shared_invoice":
            raise ValueError(
                f"object must match const 'shared_invoice', got '{object_}'"
            )

        shared_under = SharedUnder.from_dict(d.pop("shared_under"))

        as_of = datetime.datetime.fromisoformat(d.pop("as_of"))

        trade_ids = cast(list[str], d.pop("trade_ids"))

        invoice = SharedInvoiceSummary.from_dict(d.pop("invoice"))

        shared_invoice = cls(
            object_=object_,
            shared_under=shared_under,
            as_of=as_of,
            trade_ids=trade_ids,
            invoice=invoice,
        )

        return shared_invoice
