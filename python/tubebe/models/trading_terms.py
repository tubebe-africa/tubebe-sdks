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

from ..models.trading_terms_invoice_basis import (
    TradingTermsInvoiceBasis,
    check_trading_terms_invoice_basis,
)
from ..models.trading_terms_ordering import (
    TradingTermsOrdering,
    check_trading_terms_ordering,
)
from ..models.trading_terms_status import TradingTermsStatus, check_trading_terms_status
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.incoterm import Incoterm
    from ..models.money import Money
    from ..models.payment_terms import PaymentTerms
    from ..models.trading_terms_auto_accept import TradingTermsAutoAccept


T = TypeVar("T", bound="TradingTerms")


@_attrs_define
class TradingTerms:
    """A supplier's trading terms for one buyer, applied by the Order Orchestrator to the orders that buyer places (partner
    rules, roadmap 6.5). Set, changed and ended by the supplier only; the buyer can read them; nobody else can see that
    they exist. One active record per supplier and buyer.

    """

    id: str
    object_: Literal["trading_terms"]
    supplier_id: str
    buyer_id: str
    status: TradingTermsStatus
    ordering: TradingTermsOrdering
    """ paused: new orders from the buyer are refused (409 ordering_paused); running orders continue. """
    offered_products_only: bool
    """ Every order line must be priced by an offer the buyer may use (422 not_offered_to_you). """
    created_at: datetime.datetime
    updated_at: datetime.datetime
    min_order_value: Money | None | Unset = UNSET
    """ An order whose lines are all priced and whose total (before tax) is below this is refused (422
    validation_failed, field code below_minimum_order_value). """
    payment_terms: None | PaymentTerms | Unset = UNSET
    """ Copied onto every order placed under these terms. """
    auto_accept: None | TradingTermsAutoAccept | Unset = UNSET
    """ Null: you answer every order yourself. """
    note: None | str | Unset = UNSET
    """ Shown to both parties. """
    invoice_basis: TradingTermsInvoiceBasis | Unset = UNSET
    """ What you may invoice per order line (DS-284): delivered (default) or accepted (invoice on acceptance, for
    example prepayment). accepted applies to orders placed after the buyer agreed to it (POST /trading-
    terms/{id}/agree-invoice-basis); changing the basis again clears the agreement. """
    invoice_basis_agreed_at: datetime.datetime | None | Unset = UNSET
    """ When the buyer agreed to invoice_basis accepted; null otherwise. """
    incoterm: Incoterm | Unset = UNSET
    """ An Incoterms® 2020 rule with its named place (roadmap 20.25; international_trade_terms_enabled; off, a
    request that carries one is refused with 422 unknown_field). Information on the trade: Tubebe never changes a
    custodian, an owner, a price or a payment because of it. On a consignment the trace shows where risk passes
    under it (risk_transfer). """
    ended_at: datetime.datetime | None | Unset = UNSET
    end_reason: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.money import Money
        from ..models.payment_terms import PaymentTerms
        from ..models.trading_terms_auto_accept import TradingTermsAutoAccept

        id = self.id

        object_ = self.object_

        supplier_id = self.supplier_id

        buyer_id = self.buyer_id

        status: str = self.status

        ordering: str = self.ordering

        offered_products_only = self.offered_products_only

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        min_order_value: dict[str, Any] | None | Unset
        if isinstance(self.min_order_value, Unset):
            min_order_value = UNSET
        elif isinstance(self.min_order_value, Money):
            min_order_value = self.min_order_value.to_dict()
        else:
            min_order_value = self.min_order_value

        payment_terms: dict[str, Any] | None | Unset
        if isinstance(self.payment_terms, Unset):
            payment_terms = UNSET
        elif isinstance(self.payment_terms, PaymentTerms):
            payment_terms = self.payment_terms.to_dict()
        else:
            payment_terms = self.payment_terms

        auto_accept: dict[str, Any] | None | Unset
        if isinstance(self.auto_accept, Unset):
            auto_accept = UNSET
        elif isinstance(self.auto_accept, TradingTermsAutoAccept):
            auto_accept = self.auto_accept.to_dict()
        else:
            auto_accept = self.auto_accept

        note: None | str | Unset
        if isinstance(self.note, Unset):
            note = UNSET
        else:
            note = self.note

        invoice_basis: str | Unset = UNSET
        if not isinstance(self.invoice_basis, Unset):
            invoice_basis = self.invoice_basis

        invoice_basis_agreed_at: None | str | Unset
        if isinstance(self.invoice_basis_agreed_at, Unset):
            invoice_basis_agreed_at = UNSET
        elif isinstance(self.invoice_basis_agreed_at, datetime.datetime):
            invoice_basis_agreed_at = self.invoice_basis_agreed_at.isoformat()
        else:
            invoice_basis_agreed_at = self.invoice_basis_agreed_at

        incoterm: dict[str, Any] | Unset = UNSET
        if not isinstance(self.incoterm, Unset):
            incoterm = self.incoterm.to_dict()

        ended_at: None | str | Unset
        if isinstance(self.ended_at, Unset):
            ended_at = UNSET
        elif isinstance(self.ended_at, datetime.datetime):
            ended_at = self.ended_at.isoformat()
        else:
            ended_at = self.ended_at

        end_reason: None | str | Unset
        if isinstance(self.end_reason, Unset):
            end_reason = UNSET
        else:
            end_reason = self.end_reason

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "object": object_,
                "supplier_id": supplier_id,
                "buyer_id": buyer_id,
                "status": status,
                "ordering": ordering,
                "offered_products_only": offered_products_only,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )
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
        if invoice_basis_agreed_at is not UNSET:
            field_dict["invoice_basis_agreed_at"] = invoice_basis_agreed_at
        if incoterm is not UNSET:
            field_dict["incoterm"] = incoterm
        if ended_at is not UNSET:
            field_dict["ended_at"] = ended_at
        if end_reason is not UNSET:
            field_dict["end_reason"] = end_reason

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
        id = d.pop("id")

        object_ = cast(Literal["trading_terms"], d.pop("object"))
        if object_ != "trading_terms":
            raise ValueError(
                f"object must match const 'trading_terms', got '{object_}'"
            )

        supplier_id = d.pop("supplier_id")

        buyer_id = d.pop("buyer_id")

        status = check_trading_terms_status(d.pop("status"))

        ordering = check_trading_terms_ordering(d.pop("ordering"))

        offered_products_only = d.pop("offered_products_only")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        def _parse_min_order_value(data: object) -> Money | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                min_order_value_type_0 = Money.from_dict(data)

                return min_order_value_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Money | None | Unset, data)

        min_order_value = _parse_min_order_value(d.pop("min_order_value", UNSET))

        def _parse_payment_terms(data: object) -> None | PaymentTerms | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                payment_terms_type_0 = PaymentTerms.from_dict(data)

                return payment_terms_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PaymentTerms | Unset, data)

        payment_terms = _parse_payment_terms(d.pop("payment_terms", UNSET))

        def _parse_auto_accept(data: object) -> None | TradingTermsAutoAccept | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                auto_accept_type_0 = TradingTermsAutoAccept.from_dict(data)

                return auto_accept_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TradingTermsAutoAccept | Unset, data)

        auto_accept = _parse_auto_accept(d.pop("auto_accept", UNSET))

        def _parse_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        note = _parse_note(d.pop("note", UNSET))

        _invoice_basis = d.pop("invoice_basis", UNSET)
        invoice_basis: TradingTermsInvoiceBasis | Unset
        if isinstance(_invoice_basis, Unset):
            invoice_basis = UNSET
        else:
            invoice_basis = check_trading_terms_invoice_basis(_invoice_basis)

        def _parse_invoice_basis_agreed_at(
            data: object,
        ) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                invoice_basis_agreed_at_type_0 = datetime.datetime.fromisoformat(data)

                return invoice_basis_agreed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        invoice_basis_agreed_at = _parse_invoice_basis_agreed_at(
            d.pop("invoice_basis_agreed_at", UNSET)
        )

        _incoterm = d.pop("incoterm", UNSET)
        incoterm: Incoterm | Unset
        if isinstance(_incoterm, Unset):
            incoterm = UNSET
        else:
            incoterm = Incoterm.from_dict(_incoterm)

        def _parse_ended_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                ended_at_type_0 = datetime.datetime.fromisoformat(data)

                return ended_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        ended_at = _parse_ended_at(d.pop("ended_at", UNSET))

        def _parse_end_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        end_reason = _parse_end_reason(d.pop("end_reason", UNSET))

        trading_terms = cls(
            id=id,
            object_=object_,
            supplier_id=supplier_id,
            buyer_id=buyer_id,
            status=status,
            ordering=ordering,
            offered_products_only=offered_products_only,
            created_at=created_at,
            updated_at=updated_at,
            min_order_value=min_order_value,
            payment_terms=payment_terms,
            auto_accept=auto_accept,
            note=note,
            invoice_basis=invoice_basis,
            invoice_basis_agreed_at=invoice_basis_agreed_at,
            incoterm=incoterm,
            ended_at=ended_at,
            end_reason=end_reason,
        )

        trading_terms.additional_properties = d
        return trading_terms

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
