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

from ..models.credit_reason_code import CreditReasonCode, check_credit_reason_code
from ..models.invoice_paid_basis_type_1 import (
    InvoicePaidBasisType1,
    check_invoice_paid_basis_type_1,
)
from ..models.invoice_paid_basis_type_2_type_1 import (
    InvoicePaidBasisType2Type1,
    check_invoice_paid_basis_type_2_type_1,
)
from ..models.invoice_paid_basis_type_3_type_1 import (
    InvoicePaidBasisType3Type1,
    check_invoice_paid_basis_type_3_type_1,
)
from ..models.invoice_payment_status import (
    InvoicePaymentStatus,
    check_invoice_payment_status,
)
from ..models.invoice_status import InvoiceStatus, check_invoice_status
from ..models.invoice_type import InvoiceType, check_invoice_type
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.counterparty_summary import CounterpartySummary
    from ..models.custom_fields import CustomFields
    from ..models.e_tims import ETims
    from ..models.invoice_allowances_charges_item import InvoiceAllowancesChargesItem
    from ..models.invoice_line import InvoiceLine
    from ..models.invoice_payment_means import InvoicePaymentMeans
    from ..models.invoice_tax_breakdown_item import InvoiceTaxBreakdownItem
    from ..models.metadata import Metadata
    from ..models.money import Money
    from ..models.payment_terms import PaymentTerms


T = TypeVar("T", bound="Invoice")


@_attrs_define
class Invoice:
    id: str
    object_: Literal["invoice"]
    seller_id: str
    buyer_id: str
    status: InvoiceStatus
    """ draft → issued (submitted to the tax authority) → validated | rejected; validated → paid. A draft or a
    rejected invoice can be voided (POST /invoices/{id}/void) and a rejected one corrected by a new invoice with
    replaces; an issued, validated or paid invoice is reversed by a credit note only. """
    currency: str
    lines: list[InvoiceLine]
    created_at: datetime.datetime
    number: str | Unset = UNSET
    """ Seller's invoice number. """
    seller: CounterpartySummary | Unset = UNSET
    """ A party to an order, shipment or invoice, as a list row shows it: only fields of the directory profile that
    GET /organizations/{organization_id} returns for a counterparty, so it never shows more than that profile (no
    tax PIN, registration number, GLN, address or contact). The names are withheld from AI agent credentials (agent
    projection; a sole trader's name is personal data). Your own organisation appears the same way. """
    buyer: CounterpartySummary | Unset = UNSET
    """ A party to an order, shipment or invoice, as a list row shows it: only fields of the directory profile that
    GET /organizations/{organization_id} returns for a counterparty, so it never shows more than that profile (no
    tax PIN, registration number, GLN, address or contact). The names are withheld from AI agent credentials (agent
    projection; a sole trader's name is personal data). Your own organisation appears the same way. """
    seller_tax_id: str | Unset = UNSET
    """ The seller's KRA PIN, fixed when the invoice or credit note was issued (a tax invoice prints it by law), as
    it was then: a later change of the seller's PIN does not change it. Only in the answer about this one invoice
    (GET /invoices/{invoice_id}, and the invoice that issue and void return) to its seller and its buyer: never in
    GET /invoices, in events (/events and webhooks), in shared reads (/shared/invoices) or to an AI agent
    credential. Absent on a draft, on an invoice issued before the PINs were fixed, and when the seller has no PIN.
    A company's (P-prefixed) PIN is C2; an individual's or a sole trader's (A-prefixed) is C3 personal data. """
    buyer_tax_id: str | Unset = UNSET
    """ The buyer's KRA PIN, fixed at issue as seller_tax_id and returned on the same terms. Absent when the buyer
    has no PIN. """
    order_ids: list[str] | Unset = UNSET
    trade_ids: list[str] | Unset = UNSET
    """ The trades invoiced; a credit note without orders carries its invoice's. """
    prices_include_tax: bool | Unset = UNSET
    allowances_charges: list[InvoiceAllowancesChargesItem] | Unset = UNSET
    tax_breakdown: list[InvoiceTaxBreakdownItem] | Unset = UNSET
    """ Taxable amount and tax per tax class (UBL TaxSubtotal BG-23; eTIMS taxblAmtA–E, taxAmtA–E). """
    prepaid_amount: Money | Unset = UNSET
    """ A monetary amount. `amount` is a decimal string, never a float. """
    amount_due: Money | Unset = UNSET
    """ A monetary amount. `amount` is a decimal string, never a float. """
    buyer_reference: str | Unset = UNSET
    remittance_reference: str | Unset = UNSET
    """ Quote it when paying (ISO 11649 RF… by default). """
    payment_means: InvoicePaymentMeans | Unset = UNSET
    """ How to pay (UBL PaymentMeans BT-81–84; eTIMS pmtTyCd; ISO 20022 CdtrAcct). Quote remittance_reference as the
    payment reference. """
    payment_terms: PaymentTerms | Unset = UNSET
    """ Payment terms (UBL PaymentTerms BT-20). net_days sets due_date from the issue date when due_date is not
    given. """
    rounding_amount: Money | Unset = UNSET
    """ A monetary amount. `amount` is a decimal string, never a float. """
    tax_currency: str | Unset = UNSET
    """ Tax accounting currency when it differs from the invoice currency (UBL BT-6). """
    exchange_rate: str | Unset = UNSET
    """ Units of tax_currency per unit of currency. """
    exchange_rate_date: datetime.date | Unset = UNSET
    """ The date of exchange_rate (UBL TaxExchangeRate Date), set by the seller. Absent when not stated. """
    tax_total_in_tax_currency: Money | Unset = UNSET
    """ A monetary amount. `amount` is a decimal string, never a float. """
    replaces: str | Unset = UNSET
    """ The voided, tax-authority-rejected invoice this one corrects. """
    replaced_by: str | Unset = UNSET
    """ On a voided invoice: its correction. """
    void_reason: str | Unset = UNSET
    voided_at: datetime.datetime | Unset = UNSET
    delivery_ids: list[str] | Unset = UNSET
    payment_status: InvoicePaymentStatus | Unset = UNSET
    """ How far payments of this invoice are confirmed (Tubebe Rail). paid only when payments at recheck_verified or
    above (an independent re-query) cover amount_due, and then invoice.paid is emitted once; supplier_acknowledged
    when the seller acknowledged money received directly - "Marked paid by the supplier (not verified by Tubebe)",
    never paid. A buyer's claim or a cash declaration changes nothing. A validated invoice becomes status paid with
    it; an issued one keeps its eTIMS status. """
    paid_basis: (
        InvoicePaidBasisType1
        | InvoicePaidBasisType2Type1
        | InvoicePaidBasisType3Type1
        | None
        | Unset
    ) = UNSET
    """ The evidence tier that made the invoice paid. """
    issue_date: datetime.date | Unset = UNSET
    due_date: datetime.date | Unset = UNSET
    type_: InvoiceType | Unset = UNSET
    """ A credit note credits an issued commercial invoice (UBL CreditNote; eTIMS refund receipt). Amounts stay
    positive; the type gives the sign. """
    credit_note_for: str | Unset = UNSET
    """ Credit notes: the invoice credited. """
    credit_reason: str | Unset = UNSET
    credit_reason_code: CreditReasonCode | Unset = UNSET
    """ KRA's credit-note reason (eTIMS code list 4.17, rfdRsnCd 01 to 06). """
    credited_total: Money | Unset = UNSET
    """ A monetary amount. `amount` is a decimal string, never a float. """
    subtotal: Money | Unset = UNSET
    """ A monetary amount. `amount` is a decimal string, never a float. """
    tax_total: Money | Unset = UNSET
    """ A monetary amount. `amount` is a decimal string, never a float. """
    total: Money | Unset = UNSET
    """ A monetary amount. `amount` is a decimal string, never a float. """
    etims: ETims | Unset = UNSET
    """ Kenya Revenue Authority eTIMS validation of this invoice: the projection of its e-invoice (GET
    /e-invoices/{id}). status is pending only once something was sent to KRA; fiscal_state is the precise
    operational state. """
    custom_fields: CustomFields | Unset = UNSET
    """ Namespaced custom fields (`<namespace>.<field>`), typed and validated against the organisation's
    definitions. """
    metadata: Metadata | Unset = UNSET
    """ Up to 50 caller-defined string pairs for your own references. Never interpreted by Tubebe. """
    updated_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        object_ = self.object_

        seller_id = self.seller_id

        buyer_id = self.buyer_id

        status: str = self.status

        currency = self.currency

        lines = []
        for lines_item_data in self.lines:
            lines_item = lines_item_data.to_dict()
            lines.append(lines_item)

        created_at = self.created_at.isoformat()

        number = self.number

        seller: dict[str, Any] | Unset = UNSET
        if not isinstance(self.seller, Unset):
            seller = self.seller.to_dict()

        buyer: dict[str, Any] | Unset = UNSET
        if not isinstance(self.buyer, Unset):
            buyer = self.buyer.to_dict()

        seller_tax_id = self.seller_tax_id

        buyer_tax_id = self.buyer_tax_id

        order_ids: list[str] | Unset = UNSET
        if not isinstance(self.order_ids, Unset):
            order_ids = self.order_ids

        trade_ids: list[str] | Unset = UNSET
        if not isinstance(self.trade_ids, Unset):
            trade_ids = self.trade_ids

        prices_include_tax = self.prices_include_tax

        allowances_charges: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.allowances_charges, Unset):
            allowances_charges = []
            for allowances_charges_item_data in self.allowances_charges:
                allowances_charges_item = allowances_charges_item_data.to_dict()
                allowances_charges.append(allowances_charges_item)

        tax_breakdown: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.tax_breakdown, Unset):
            tax_breakdown = []
            for tax_breakdown_item_data in self.tax_breakdown:
                tax_breakdown_item = tax_breakdown_item_data.to_dict()
                tax_breakdown.append(tax_breakdown_item)

        prepaid_amount: dict[str, Any] | Unset = UNSET
        if not isinstance(self.prepaid_amount, Unset):
            prepaid_amount = self.prepaid_amount.to_dict()

        amount_due: dict[str, Any] | Unset = UNSET
        if not isinstance(self.amount_due, Unset):
            amount_due = self.amount_due.to_dict()

        buyer_reference = self.buyer_reference

        remittance_reference = self.remittance_reference

        payment_means: dict[str, Any] | Unset = UNSET
        if not isinstance(self.payment_means, Unset):
            payment_means = self.payment_means.to_dict()

        payment_terms: dict[str, Any] | Unset = UNSET
        if not isinstance(self.payment_terms, Unset):
            payment_terms = self.payment_terms.to_dict()

        rounding_amount: dict[str, Any] | Unset = UNSET
        if not isinstance(self.rounding_amount, Unset):
            rounding_amount = self.rounding_amount.to_dict()

        tax_currency = self.tax_currency

        exchange_rate = self.exchange_rate

        exchange_rate_date: str | Unset = UNSET
        if not isinstance(self.exchange_rate_date, Unset):
            exchange_rate_date = self.exchange_rate_date.isoformat()

        tax_total_in_tax_currency: dict[str, Any] | Unset = UNSET
        if not isinstance(self.tax_total_in_tax_currency, Unset):
            tax_total_in_tax_currency = self.tax_total_in_tax_currency.to_dict()

        replaces = self.replaces

        replaced_by = self.replaced_by

        void_reason = self.void_reason

        voided_at: str | Unset = UNSET
        if not isinstance(self.voided_at, Unset):
            voided_at = self.voided_at.isoformat()

        delivery_ids: list[str] | Unset = UNSET
        if not isinstance(self.delivery_ids, Unset):
            delivery_ids = self.delivery_ids

        payment_status: str | Unset = UNSET
        if not isinstance(self.payment_status, Unset):
            payment_status = self.payment_status

        paid_basis: None | str | Unset
        if isinstance(self.paid_basis, Unset):
            paid_basis = UNSET
        elif (
            isinstance(self.paid_basis, str)
            or isinstance(self.paid_basis, str)
            or isinstance(self.paid_basis, str)
        ):
            paid_basis = self.paid_basis
        else:
            paid_basis = self.paid_basis

        issue_date: str | Unset = UNSET
        if not isinstance(self.issue_date, Unset):
            issue_date = self.issue_date.isoformat()

        due_date: str | Unset = UNSET
        if not isinstance(self.due_date, Unset):
            due_date = self.due_date.isoformat()

        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_

        credit_note_for = self.credit_note_for

        credit_reason = self.credit_reason

        credit_reason_code: str | Unset = UNSET
        if not isinstance(self.credit_reason_code, Unset):
            credit_reason_code = self.credit_reason_code

        credited_total: dict[str, Any] | Unset = UNSET
        if not isinstance(self.credited_total, Unset):
            credited_total = self.credited_total.to_dict()

        subtotal: dict[str, Any] | Unset = UNSET
        if not isinstance(self.subtotal, Unset):
            subtotal = self.subtotal.to_dict()

        tax_total: dict[str, Any] | Unset = UNSET
        if not isinstance(self.tax_total, Unset):
            tax_total = self.tax_total.to_dict()

        total: dict[str, Any] | Unset = UNSET
        if not isinstance(self.total, Unset):
            total = self.total.to_dict()

        etims: dict[str, Any] | Unset = UNSET
        if not isinstance(self.etims, Unset):
            etims = self.etims.to_dict()

        custom_fields: dict[str, Any] | Unset = UNSET
        if not isinstance(self.custom_fields, Unset):
            custom_fields = self.custom_fields.to_dict()

        metadata: dict[str, Any] | Unset = UNSET
        if not isinstance(self.metadata, Unset):
            metadata = self.metadata.to_dict()

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "object": object_,
                "seller_id": seller_id,
                "buyer_id": buyer_id,
                "status": status,
                "currency": currency,
                "lines": lines,
                "created_at": created_at,
            }
        )
        if number is not UNSET:
            field_dict["number"] = number
        if seller is not UNSET:
            field_dict["seller"] = seller
        if buyer is not UNSET:
            field_dict["buyer"] = buyer
        if seller_tax_id is not UNSET:
            field_dict["seller_tax_id"] = seller_tax_id
        if buyer_tax_id is not UNSET:
            field_dict["buyer_tax_id"] = buyer_tax_id
        if order_ids is not UNSET:
            field_dict["order_ids"] = order_ids
        if trade_ids is not UNSET:
            field_dict["trade_ids"] = trade_ids
        if prices_include_tax is not UNSET:
            field_dict["prices_include_tax"] = prices_include_tax
        if allowances_charges is not UNSET:
            field_dict["allowances_charges"] = allowances_charges
        if tax_breakdown is not UNSET:
            field_dict["tax_breakdown"] = tax_breakdown
        if prepaid_amount is not UNSET:
            field_dict["prepaid_amount"] = prepaid_amount
        if amount_due is not UNSET:
            field_dict["amount_due"] = amount_due
        if buyer_reference is not UNSET:
            field_dict["buyer_reference"] = buyer_reference
        if remittance_reference is not UNSET:
            field_dict["remittance_reference"] = remittance_reference
        if payment_means is not UNSET:
            field_dict["payment_means"] = payment_means
        if payment_terms is not UNSET:
            field_dict["payment_terms"] = payment_terms
        if rounding_amount is not UNSET:
            field_dict["rounding_amount"] = rounding_amount
        if tax_currency is not UNSET:
            field_dict["tax_currency"] = tax_currency
        if exchange_rate is not UNSET:
            field_dict["exchange_rate"] = exchange_rate
        if exchange_rate_date is not UNSET:
            field_dict["exchange_rate_date"] = exchange_rate_date
        if tax_total_in_tax_currency is not UNSET:
            field_dict["tax_total_in_tax_currency"] = tax_total_in_tax_currency
        if replaces is not UNSET:
            field_dict["replaces"] = replaces
        if replaced_by is not UNSET:
            field_dict["replaced_by"] = replaced_by
        if void_reason is not UNSET:
            field_dict["void_reason"] = void_reason
        if voided_at is not UNSET:
            field_dict["voided_at"] = voided_at
        if delivery_ids is not UNSET:
            field_dict["delivery_ids"] = delivery_ids
        if payment_status is not UNSET:
            field_dict["payment_status"] = payment_status
        if paid_basis is not UNSET:
            field_dict["paid_basis"] = paid_basis
        if issue_date is not UNSET:
            field_dict["issue_date"] = issue_date
        if due_date is not UNSET:
            field_dict["due_date"] = due_date
        if type_ is not UNSET:
            field_dict["type"] = type_
        if credit_note_for is not UNSET:
            field_dict["credit_note_for"] = credit_note_for
        if credit_reason is not UNSET:
            field_dict["credit_reason"] = credit_reason
        if credit_reason_code is not UNSET:
            field_dict["credit_reason_code"] = credit_reason_code
        if credited_total is not UNSET:
            field_dict["credited_total"] = credited_total
        if subtotal is not UNSET:
            field_dict["subtotal"] = subtotal
        if tax_total is not UNSET:
            field_dict["tax_total"] = tax_total
        if total is not UNSET:
            field_dict["total"] = total
        if etims is not UNSET:
            field_dict["etims"] = etims
        if custom_fields is not UNSET:
            field_dict["custom_fields"] = custom_fields
        if metadata is not UNSET:
            field_dict["metadata"] = metadata
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.counterparty_summary import CounterpartySummary
        from ..models.custom_fields import CustomFields
        from ..models.e_tims import ETims
        from ..models.invoice_allowances_charges_item import (
            InvoiceAllowancesChargesItem,
        )
        from ..models.invoice_line import InvoiceLine
        from ..models.invoice_payment_means import InvoicePaymentMeans
        from ..models.invoice_tax_breakdown_item import (
            InvoiceTaxBreakdownItem,
        )
        from ..models.metadata import Metadata
        from ..models.money import Money
        from ..models.payment_terms import PaymentTerms

        d = dict(src_dict)
        id = d.pop("id")

        object_ = cast(Literal["invoice"], d.pop("object"))
        if object_ != "invoice":
            raise ValueError(f"object must match const 'invoice', got '{object_}'")

        seller_id = d.pop("seller_id")

        buyer_id = d.pop("buyer_id")

        status = check_invoice_status(d.pop("status"))

        currency = d.pop("currency")

        lines = []
        _lines = d.pop("lines")
        for lines_item_data in _lines:
            lines_item = InvoiceLine.from_dict(lines_item_data)

            lines.append(lines_item)

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        number = d.pop("number", UNSET)

        _seller = d.pop("seller", UNSET)
        seller: CounterpartySummary | Unset
        if isinstance(_seller, Unset):
            seller = UNSET
        else:
            seller = CounterpartySummary.from_dict(_seller)

        _buyer = d.pop("buyer", UNSET)
        buyer: CounterpartySummary | Unset
        if isinstance(_buyer, Unset):
            buyer = UNSET
        else:
            buyer = CounterpartySummary.from_dict(_buyer)

        seller_tax_id = d.pop("seller_tax_id", UNSET)

        buyer_tax_id = d.pop("buyer_tax_id", UNSET)

        order_ids = cast(list[str], d.pop("order_ids", UNSET))

        trade_ids = cast(list[str], d.pop("trade_ids", UNSET))

        prices_include_tax = d.pop("prices_include_tax", UNSET)

        _allowances_charges = d.pop("allowances_charges", UNSET)
        allowances_charges: list[InvoiceAllowancesChargesItem] | Unset = UNSET
        if _allowances_charges is not UNSET:
            allowances_charges = []
            for allowances_charges_item_data in _allowances_charges:
                allowances_charges_item = InvoiceAllowancesChargesItem.from_dict(
                    allowances_charges_item_data
                )

                allowances_charges.append(allowances_charges_item)

        _tax_breakdown = d.pop("tax_breakdown", UNSET)
        tax_breakdown: list[InvoiceTaxBreakdownItem] | Unset = UNSET
        if _tax_breakdown is not UNSET:
            tax_breakdown = []
            for tax_breakdown_item_data in _tax_breakdown:
                tax_breakdown_item = InvoiceTaxBreakdownItem.from_dict(
                    tax_breakdown_item_data
                )

                tax_breakdown.append(tax_breakdown_item)

        _prepaid_amount = d.pop("prepaid_amount", UNSET)
        prepaid_amount: Money | Unset
        if isinstance(_prepaid_amount, Unset):
            prepaid_amount = UNSET
        else:
            prepaid_amount = Money.from_dict(_prepaid_amount)

        _amount_due = d.pop("amount_due", UNSET)
        amount_due: Money | Unset
        if isinstance(_amount_due, Unset):
            amount_due = UNSET
        else:
            amount_due = Money.from_dict(_amount_due)

        buyer_reference = d.pop("buyer_reference", UNSET)

        remittance_reference = d.pop("remittance_reference", UNSET)

        _payment_means = d.pop("payment_means", UNSET)
        payment_means: InvoicePaymentMeans | Unset
        if isinstance(_payment_means, Unset):
            payment_means = UNSET
        else:
            payment_means = InvoicePaymentMeans.from_dict(_payment_means)

        _payment_terms = d.pop("payment_terms", UNSET)
        payment_terms: PaymentTerms | Unset
        if isinstance(_payment_terms, Unset):
            payment_terms = UNSET
        else:
            payment_terms = PaymentTerms.from_dict(_payment_terms)

        _rounding_amount = d.pop("rounding_amount", UNSET)
        rounding_amount: Money | Unset
        if isinstance(_rounding_amount, Unset):
            rounding_amount = UNSET
        else:
            rounding_amount = Money.from_dict(_rounding_amount)

        tax_currency = d.pop("tax_currency", UNSET)

        exchange_rate = d.pop("exchange_rate", UNSET)

        _exchange_rate_date = d.pop("exchange_rate_date", UNSET)
        exchange_rate_date: datetime.date | Unset
        if isinstance(_exchange_rate_date, Unset):
            exchange_rate_date = UNSET
        else:
            exchange_rate_date = datetime.date.fromisoformat(_exchange_rate_date)

        _tax_total_in_tax_currency = d.pop("tax_total_in_tax_currency", UNSET)
        tax_total_in_tax_currency: Money | Unset
        if isinstance(_tax_total_in_tax_currency, Unset):
            tax_total_in_tax_currency = UNSET
        else:
            tax_total_in_tax_currency = Money.from_dict(_tax_total_in_tax_currency)

        replaces = d.pop("replaces", UNSET)

        replaced_by = d.pop("replaced_by", UNSET)

        void_reason = d.pop("void_reason", UNSET)

        _voided_at = d.pop("voided_at", UNSET)
        voided_at: datetime.datetime | Unset
        if isinstance(_voided_at, Unset):
            voided_at = UNSET
        else:
            voided_at = datetime.datetime.fromisoformat(_voided_at)

        delivery_ids = cast(list[str], d.pop("delivery_ids", UNSET))

        _payment_status = d.pop("payment_status", UNSET)
        payment_status: InvoicePaymentStatus | Unset
        if isinstance(_payment_status, Unset):
            payment_status = UNSET
        else:
            payment_status = check_invoice_payment_status(_payment_status)

        def _parse_paid_basis(
            data: object,
        ) -> (
            InvoicePaidBasisType1
            | InvoicePaidBasisType2Type1
            | InvoicePaidBasisType3Type1
            | None
            | Unset
        ):
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                paid_basis_type_1 = check_invoice_paid_basis_type_1(data)

                return paid_basis_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                paid_basis_type_2_type_1 = check_invoice_paid_basis_type_2_type_1(data)

                return paid_basis_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                paid_basis_type_3_type_1 = check_invoice_paid_basis_type_3_type_1(data)

                return paid_basis_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                InvoicePaidBasisType1
                | InvoicePaidBasisType2Type1
                | InvoicePaidBasisType3Type1
                | None
                | Unset,
                data,
            )

        paid_basis = _parse_paid_basis(d.pop("paid_basis", UNSET))

        _issue_date = d.pop("issue_date", UNSET)
        issue_date: datetime.date | Unset
        if isinstance(_issue_date, Unset):
            issue_date = UNSET
        else:
            issue_date = datetime.date.fromisoformat(_issue_date)

        _due_date = d.pop("due_date", UNSET)
        due_date: datetime.date | Unset
        if isinstance(_due_date, Unset):
            due_date = UNSET
        else:
            due_date = datetime.date.fromisoformat(_due_date)

        _type_ = d.pop("type", UNSET)
        type_: InvoiceType | Unset
        if isinstance(_type_, Unset):
            type_ = UNSET
        else:
            type_ = check_invoice_type(_type_)

        credit_note_for = d.pop("credit_note_for", UNSET)

        credit_reason = d.pop("credit_reason", UNSET)

        _credit_reason_code = d.pop("credit_reason_code", UNSET)
        credit_reason_code: CreditReasonCode | Unset
        if isinstance(_credit_reason_code, Unset):
            credit_reason_code = UNSET
        else:
            credit_reason_code = check_credit_reason_code(_credit_reason_code)

        _credited_total = d.pop("credited_total", UNSET)
        credited_total: Money | Unset
        if isinstance(_credited_total, Unset):
            credited_total = UNSET
        else:
            credited_total = Money.from_dict(_credited_total)

        _subtotal = d.pop("subtotal", UNSET)
        subtotal: Money | Unset
        if isinstance(_subtotal, Unset):
            subtotal = UNSET
        else:
            subtotal = Money.from_dict(_subtotal)

        _tax_total = d.pop("tax_total", UNSET)
        tax_total: Money | Unset
        if isinstance(_tax_total, Unset):
            tax_total = UNSET
        else:
            tax_total = Money.from_dict(_tax_total)

        _total = d.pop("total", UNSET)
        total: Money | Unset
        if isinstance(_total, Unset):
            total = UNSET
        else:
            total = Money.from_dict(_total)

        _etims = d.pop("etims", UNSET)
        etims: ETims | Unset
        if isinstance(_etims, Unset):
            etims = UNSET
        else:
            etims = ETims.from_dict(_etims)

        _custom_fields = d.pop("custom_fields", UNSET)
        custom_fields: CustomFields | Unset
        if isinstance(_custom_fields, Unset):
            custom_fields = UNSET
        else:
            custom_fields = CustomFields.from_dict(_custom_fields)

        _metadata = d.pop("metadata", UNSET)
        metadata: Metadata | Unset
        if isinstance(_metadata, Unset):
            metadata = UNSET
        else:
            metadata = Metadata.from_dict(_metadata)

        _updated_at = d.pop("updated_at", UNSET)
        updated_at: datetime.datetime | Unset
        if isinstance(_updated_at, Unset):
            updated_at = UNSET
        else:
            updated_at = datetime.datetime.fromisoformat(_updated_at)

        invoice = cls(
            id=id,
            object_=object_,
            seller_id=seller_id,
            buyer_id=buyer_id,
            status=status,
            currency=currency,
            lines=lines,
            created_at=created_at,
            number=number,
            seller=seller,
            buyer=buyer,
            seller_tax_id=seller_tax_id,
            buyer_tax_id=buyer_tax_id,
            order_ids=order_ids,
            trade_ids=trade_ids,
            prices_include_tax=prices_include_tax,
            allowances_charges=allowances_charges,
            tax_breakdown=tax_breakdown,
            prepaid_amount=prepaid_amount,
            amount_due=amount_due,
            buyer_reference=buyer_reference,
            remittance_reference=remittance_reference,
            payment_means=payment_means,
            payment_terms=payment_terms,
            rounding_amount=rounding_amount,
            tax_currency=tax_currency,
            exchange_rate=exchange_rate,
            exchange_rate_date=exchange_rate_date,
            tax_total_in_tax_currency=tax_total_in_tax_currency,
            replaces=replaces,
            replaced_by=replaced_by,
            void_reason=void_reason,
            voided_at=voided_at,
            delivery_ids=delivery_ids,
            payment_status=payment_status,
            paid_basis=paid_basis,
            issue_date=issue_date,
            due_date=due_date,
            type_=type_,
            credit_note_for=credit_note_for,
            credit_reason=credit_reason,
            credit_reason_code=credit_reason_code,
            credited_total=credited_total,
            subtotal=subtotal,
            tax_total=tax_total,
            total=total,
            etims=etims,
            custom_fields=custom_fields,
            metadata=metadata,
            updated_at=updated_at,
        )

        invoice.additional_properties = d
        return invoice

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
