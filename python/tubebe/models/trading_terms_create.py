# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.trading_terms_create_invoice_basis import (
    TradingTermsCreateInvoiceBasis,
    check_trading_terms_create_invoice_basis,
)
from ..models.trading_terms_create_ordering import (
    TradingTermsCreateOrdering,
    check_trading_terms_create_ordering,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.incoterm import Incoterm
    from ..models.money import Money
    from ..models.payment_terms import PaymentTerms
    from ..models.trading_terms_auto_accept import TradingTermsAutoAccept


T = TypeVar("T", bound="TradingTermsCreate")


@_attrs_define
class TradingTermsCreate:
    buyer_id: str
    ordering: TradingTermsCreateOrdering | Unset = "open"
    offered_products_only: bool | Unset = False
    min_order_value: Money | Unset = UNSET
    """ A monetary amount. `amount` is a decimal string, never a float. """
    payment_terms: PaymentTerms | Unset = UNSET
    """ Payment terms (G7; UBL PaymentTerms BT-20). net_days sets due_date from the issue date when due_date is not
    given. """
    auto_accept: TradingTermsAutoAccept | Unset = UNSET
    """ Standing acceptance: an order that passes the terms, has every line priced and is at most max_order_value is
    accepted in full by the Order Orchestrator on your behalf (order.accepted, billed to you as any acceptance).
    Anything else waits for you, as an order always does. Money terms must share one currency, and orders under them
    must use it. """
    note: str | Unset = UNSET
    invoice_basis: TradingTermsCreateInvoiceBasis | Unset = "delivered"
    incoterm: Incoterm | Unset = UNSET
    """ An Incoterms® 2020 rule with its named place (roadmap 20.25; international_trade_terms_enabled; off, a
    request that carries one is refused with 422 unknown_field). Information on the trade: Tubebe never changes a
    custodian, an owner, a price or a payment because of it. On a consignment the trace shows where risk passes
    under it (risk_transfer). """

    def to_dict(self) -> dict[str, Any]:
        buyer_id = self.buyer_id

        ordering: str | Unset = UNSET
        if not isinstance(self.ordering, Unset):
            ordering = self.ordering

        offered_products_only = self.offered_products_only

        min_order_value: dict[str, Any] | Unset = UNSET
        if not isinstance(self.min_order_value, Unset):
            min_order_value = self.min_order_value.to_dict()

        payment_terms: dict[str, Any] | Unset = UNSET
        if not isinstance(self.payment_terms, Unset):
            payment_terms = self.payment_terms.to_dict()

        auto_accept: dict[str, Any] | Unset = UNSET
        if not isinstance(self.auto_accept, Unset):
            auto_accept = self.auto_accept.to_dict()

        note = self.note

        invoice_basis: str | Unset = UNSET
        if not isinstance(self.invoice_basis, Unset):
            invoice_basis = self.invoice_basis

        incoterm: dict[str, Any] | Unset = UNSET
        if not isinstance(self.incoterm, Unset):
            incoterm = self.incoterm.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "buyer_id": buyer_id,
            }
        )
        if ordering is not UNSET:
            field_dict["ordering"] = ordering
        if offered_products_only is not UNSET:
            field_dict["offered_products_only"] = offered_products_only
        if min_order_value is not UNSET:
            field_dict["min_order_value"] = min_order_value
        if payment_terms is not UNSET:
            field_dict["payment_terms"] = payment_terms
        if auto_accept is not UNSET:
            field_dict["auto_accept"] = auto_accept
        if note is not UNSET:
            field_dict["note"] = note
        if invoice_basis is not UNSET:
            field_dict["invoice_basis"] = invoice_basis
        if incoterm is not UNSET:
            field_dict["incoterm"] = incoterm

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.incoterm import Incoterm
        from ..models.money import Money
        from ..models.payment_terms import PaymentTerms
        from ..models.trading_terms_auto_accept import (
            TradingTermsAutoAccept,
        )

        d = dict(src_dict)
        buyer_id = d.pop("buyer_id")

        _ordering = d.pop("ordering", UNSET)
        ordering: TradingTermsCreateOrdering | Unset
        if isinstance(_ordering, Unset):
            ordering = UNSET
        else:
            ordering = check_trading_terms_create_ordering(_ordering)

        offered_products_only = d.pop("offered_products_only", UNSET)

        _min_order_value = d.pop("min_order_value", UNSET)
        min_order_value: Money | Unset
        if isinstance(_min_order_value, Unset):
            min_order_value = UNSET
        else:
            min_order_value = Money.from_dict(_min_order_value)

        _payment_terms = d.pop("payment_terms", UNSET)
        payment_terms: PaymentTerms | Unset
        if isinstance(_payment_terms, Unset):
            payment_terms = UNSET
        else:
            payment_terms = PaymentTerms.from_dict(_payment_terms)

        _auto_accept = d.pop("auto_accept", UNSET)
        auto_accept: TradingTermsAutoAccept | Unset
        if isinstance(_auto_accept, Unset):
            auto_accept = UNSET
        else:
            auto_accept = TradingTermsAutoAccept.from_dict(_auto_accept)

        note = d.pop("note", UNSET)

        _invoice_basis = d.pop("invoice_basis", UNSET)
        invoice_basis: TradingTermsCreateInvoiceBasis | Unset
        if isinstance(_invoice_basis, Unset):
            invoice_basis = UNSET
        else:
            invoice_basis = check_trading_terms_create_invoice_basis(_invoice_basis)

        _incoterm = d.pop("incoterm", UNSET)
        incoterm: Incoterm | Unset
        if isinstance(_incoterm, Unset):
            incoterm = UNSET
        else:
            incoterm = Incoterm.from_dict(_incoterm)

        trading_terms_create = cls(
            buyer_id=buyer_id,
            ordering=ordering,
            offered_products_only=offered_products_only,
            min_order_value=min_order_value,
            payment_terms=payment_terms,
            auto_accept=auto_accept,
            note=note,
            invoice_basis=invoice_basis,
            incoterm=incoterm,
        )

        return trading_terms_create
