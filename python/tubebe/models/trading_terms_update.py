# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.trading_terms_update_invoice_basis import (
    TradingTermsUpdateInvoiceBasis,
    check_trading_terms_update_invoice_basis,
)
from ..models.trading_terms_update_ordering import (
    TradingTermsUpdateOrdering,
    check_trading_terms_update_ordering,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.incoterm import Incoterm
    from ..models.money import Money
    from ..models.payment_terms import PaymentTerms
    from ..models.trading_terms_auto_accept import TradingTermsAutoAccept


T = TypeVar("T", bound="TradingTermsUpdate")


@_attrs_define
class TradingTermsUpdate:
    """Change one or more terms; null clears an optional term."""

    ordering: TradingTermsUpdateOrdering | Unset = UNSET
    offered_products_only: bool | Unset = UNSET
    min_order_value: Money | None | Unset = UNSET
    payment_terms: None | PaymentTerms | Unset = UNSET
    auto_accept: None | TradingTermsAutoAccept | Unset = UNSET
    note: None | str | Unset = UNSET
    invoice_basis: TradingTermsUpdateInvoiceBasis | Unset = UNSET
    """ A change clears the buyer's agreement. """
    incoterm: Incoterm | None | Unset = UNSET
    """ Orders placed from then on take it; orders already placed keep theirs. """

    def to_dict(self) -> dict[str, Any]:
        from ..models.incoterm import Incoterm
        from ..models.money import Money
        from ..models.payment_terms import PaymentTerms
        from ..models.trading_terms_auto_accept import (
            TradingTermsAutoAccept,
        )

        ordering: str | Unset = UNSET
        if not isinstance(self.ordering, Unset):
            ordering = self.ordering

        offered_products_only = self.offered_products_only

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

        incoterm: dict[str, Any] | None | Unset
        if isinstance(self.incoterm, Unset):
            incoterm = UNSET
        elif isinstance(self.incoterm, Incoterm):
            incoterm = self.incoterm.to_dict()
        else:
            incoterm = self.incoterm

        field_dict: dict[str, Any] = {}

        field_dict.update({})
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
        _ordering = d.pop("ordering", UNSET)
        ordering: TradingTermsUpdateOrdering | Unset
        if isinstance(_ordering, Unset):
            ordering = UNSET
        else:
            ordering = check_trading_terms_update_ordering(_ordering)

        offered_products_only = d.pop("offered_products_only", UNSET)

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
        invoice_basis: TradingTermsUpdateInvoiceBasis | Unset
        if isinstance(_invoice_basis, Unset):
            invoice_basis = UNSET
        else:
            invoice_basis = check_trading_terms_update_invoice_basis(_invoice_basis)

        def _parse_incoterm(data: object) -> Incoterm | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                incoterm_type_0 = Incoterm.from_dict(data)

                return incoterm_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Incoterm | None | Unset, data)

        incoterm = _parse_incoterm(d.pop("incoterm", UNSET))

        trading_terms_update = cls(
            ordering=ordering,
            offered_products_only=offered_products_only,
            min_order_value=min_order_value,
            payment_terms=payment_terms,
            auto_accept=auto_accept,
            note=note,
            invoice_basis=invoice_basis,
            incoterm=incoterm,
        )

        return trading_terms_update
