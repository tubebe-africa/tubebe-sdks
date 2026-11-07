# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.credit_reason_code import CreditReasonCode, check_credit_reason_code
from ..models.invoice_create_type import InvoiceCreateType, check_invoice_create_type
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.custom_fields import CustomFields
    from ..models.invoice_create_allowances_charges_item import (
        InvoiceCreateAllowancesChargesItem,
    )
    from ..models.invoice_create_lines_item import InvoiceCreateLinesItem
    from ..models.invoice_create_payment_means import InvoiceCreatePaymentMeans
    from ..models.metadata import Metadata
    from ..models.money import Money
    from ..models.payment_terms import PaymentTerms


T = TypeVar("T", bound="InvoiceCreate")


@_attrs_define
class InvoiceCreate:
    buyer_id: str
    currency: str
    lines: list[InvoiceCreateLinesItem]
    number: str | Unset = UNSET
    order_ids: list[str] | Unset = UNSET
    delivery_ids: list[str] | Unset = UNSET
    """ Invoice what was delivered; lines can be pre-filled from these. """
    issue_date: datetime.date | Unset = UNSET
    due_date: datetime.date | Unset = UNSET
    type_: InvoiceCreateType | Unset = "commercial"
    """ Reverse invoicing (the buyer issuing the tax invoice for its seller; types reverse_invoice, self_billed) is
    not supported and is refused with 422 reverse_invoicing_not_supported (G1 decision D11). """
    credit_note_for: str | Unset = UNSET
    """ Required for a credit note: your issued commercial invoice to the same buyer, in the same currency. Credit
    notes for an invoice never add up to more than its total. """
    credit_reason: str | Unset = UNSET
    """ Required for a credit note. """
    credit_reason_code: CreditReasonCode | Unset = UNSET
    """ KRA's credit-note reason (eTIMS code list 4.17, rfdRsnCd 01 to 06). """
    prices_include_tax: bool | Unset = False
    """ Unit prices, discounts and charges include tax (Kenyan retail presentation); tax is then extracted per line
    (G5). """
    allowances_charges: list[InvoiceCreateAllowancesChargesItem] | Unset = UNSET
    """ Header discounts (allowance) and charges such as delivery (charge), each with its own tax class (G6; UBL
    AllowanceCharge). """
    prepaid_amount: Money | Unset = UNSET
    """ A monetary amount. `amount` is a decimal string, never a float. """
    buyer_reference: str | Unset = UNSET
    """ The buyer's own reference, e.g. a cost centre or contract (G9; Peppol BT-10). """
    remittance_reference: str | Unset = UNSET
    """ Defaults to an ISO 11649 creditor reference (RF…) from the invoice number or ID (G11). """
    payment_means: InvoiceCreatePaymentMeans | Unset = UNSET
    """ How to pay (G7). credit_transfer needs a bank_account or iban; mobile_money an mpesa_paybill or mpesa_till.
    """
    payment_terms: PaymentTerms | Unset = UNSET
    """ Payment terms (G7; UBL PaymentTerms BT-20). net_days sets due_date from the issue date when due_date is not
    given. """
    rounding_amount: Money | Unset = UNSET
    """ A monetary amount. `amount` is a decimal string, never a float. """
    tax_currency: str | Unset = UNSET
    """ With exchange_rate, for an invoice whose tax is accounted in another currency (G10). """
    exchange_rate: str | Unset = UNSET
    """ Units of tax_currency per unit of currency. """
    exchange_rate_date: datetime.date | Unset = UNSET
    """ Roadmap 20.26 (international_trade_terms_enabled; off: 422 unknown_field): the date of exchange_rate; needs
    it (422 needs_exchange_rate). Shown with the rate; nothing is converted. """
    replaces: str | Unset = UNSET
    """ Correct an invoice the tax authority rejected: void it, then create its correction with replaces (same buyer
    and type; the number may be reused) (G26). """
    custom_fields: CustomFields | Unset = UNSET
    """ Namespaced custom fields (`<namespace>.<field>`), typed and validated against the organisation's
    definitions. """
    metadata: Metadata | Unset = UNSET
    """ Up to 50 caller-defined string pairs for your own references. Never interpreted by Tubebe. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        buyer_id = self.buyer_id

        currency = self.currency

        lines = []
        for lines_item_data in self.lines:
            lines_item = lines_item_data.to_dict()
            lines.append(lines_item)

        number = self.number

        order_ids: list[str] | Unset = UNSET
        if not isinstance(self.order_ids, Unset):
            order_ids = self.order_ids

        delivery_ids: list[str] | Unset = UNSET
        if not isinstance(self.delivery_ids, Unset):
            delivery_ids = self.delivery_ids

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

        prices_include_tax = self.prices_include_tax

        allowances_charges: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.allowances_charges, Unset):
            allowances_charges = []
            for allowances_charges_item_data in self.allowances_charges:
                allowances_charges_item = allowances_charges_item_data.to_dict()
                allowances_charges.append(allowances_charges_item)

        prepaid_amount: dict[str, Any] | Unset = UNSET
        if not isinstance(self.prepaid_amount, Unset):
            prepaid_amount = self.prepaid_amount.to_dict()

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

        replaces = self.replaces

        custom_fields: dict[str, Any] | Unset = UNSET
        if not isinstance(self.custom_fields, Unset):
            custom_fields = self.custom_fields.to_dict()

        metadata: dict[str, Any] | Unset = UNSET
        if not isinstance(self.metadata, Unset):
            metadata = self.metadata.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "buyer_id": buyer_id,
                "currency": currency,
                "lines": lines,
            }
        )
        if number is not UNSET:
            field_dict["number"] = number
        if order_ids is not UNSET:
            field_dict["order_ids"] = order_ids
        if delivery_ids is not UNSET:
            field_dict["delivery_ids"] = delivery_ids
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
        if prices_include_tax is not UNSET:
            field_dict["prices_include_tax"] = prices_include_tax
        if allowances_charges is not UNSET:
            field_dict["allowances_charges"] = allowances_charges
        if prepaid_amount is not UNSET:
            field_dict["prepaid_amount"] = prepaid_amount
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
        if replaces is not UNSET:
            field_dict["replaces"] = replaces
        if custom_fields is not UNSET:
            field_dict["custom_fields"] = custom_fields
        if metadata is not UNSET:
            field_dict["metadata"] = metadata

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.custom_fields import CustomFields
        from ..models.invoice_create_allowances_charges_item import (
            InvoiceCreateAllowancesChargesItem,
        )
        from ..models.invoice_create_lines_item import (
            InvoiceCreateLinesItem,
        )
        from ..models.invoice_create_payment_means import (
            InvoiceCreatePaymentMeans,
        )
        from ..models.metadata import Metadata
        from ..models.money import Money
        from ..models.payment_terms import PaymentTerms

        d = dict(src_dict)
        buyer_id = d.pop("buyer_id")

        currency = d.pop("currency")

        lines = []
        _lines = d.pop("lines")
        for lines_item_data in _lines:
            lines_item = InvoiceCreateLinesItem.from_dict(lines_item_data)

            lines.append(lines_item)

        number = d.pop("number", UNSET)

        order_ids = cast(list[str], d.pop("order_ids", UNSET))

        delivery_ids = cast(list[str], d.pop("delivery_ids", UNSET))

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
        type_: InvoiceCreateType | Unset
        if isinstance(_type_, Unset):
            type_ = UNSET
        else:
            type_ = check_invoice_create_type(_type_)

        credit_note_for = d.pop("credit_note_for", UNSET)

        credit_reason = d.pop("credit_reason", UNSET)

        _credit_reason_code = d.pop("credit_reason_code", UNSET)
        credit_reason_code: CreditReasonCode | Unset
        if isinstance(_credit_reason_code, Unset):
            credit_reason_code = UNSET
        else:
            credit_reason_code = check_credit_reason_code(_credit_reason_code)

        prices_include_tax = d.pop("prices_include_tax", UNSET)

        _allowances_charges = d.pop("allowances_charges", UNSET)
        allowances_charges: list[InvoiceCreateAllowancesChargesItem] | Unset = UNSET
        if _allowances_charges is not UNSET:
            allowances_charges = []
            for allowances_charges_item_data in _allowances_charges:
                allowances_charges_item = InvoiceCreateAllowancesChargesItem.from_dict(
                    allowances_charges_item_data
                )

                allowances_charges.append(allowances_charges_item)

        _prepaid_amount = d.pop("prepaid_amount", UNSET)
        prepaid_amount: Money | Unset
        if isinstance(_prepaid_amount, Unset):
            prepaid_amount = UNSET
        else:
            prepaid_amount = Money.from_dict(_prepaid_amount)

        buyer_reference = d.pop("buyer_reference", UNSET)

        remittance_reference = d.pop("remittance_reference", UNSET)

        _payment_means = d.pop("payment_means", UNSET)
        payment_means: InvoiceCreatePaymentMeans | Unset
        if isinstance(_payment_means, Unset):
            payment_means = UNSET
        else:
            payment_means = InvoiceCreatePaymentMeans.from_dict(_payment_means)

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

        replaces = d.pop("replaces", UNSET)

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

        invoice_create = cls(
            buyer_id=buyer_id,
            currency=currency,
            lines=lines,
            number=number,
            order_ids=order_ids,
            delivery_ids=delivery_ids,
            issue_date=issue_date,
            due_date=due_date,
            type_=type_,
            credit_note_for=credit_note_for,
            credit_reason=credit_reason,
            credit_reason_code=credit_reason_code,
            prices_include_tax=prices_include_tax,
            allowances_charges=allowances_charges,
            prepaid_amount=prepaid_amount,
            buyer_reference=buyer_reference,
            remittance_reference=remittance_reference,
            payment_means=payment_means,
            payment_terms=payment_terms,
            rounding_amount=rounding_amount,
            tax_currency=tax_currency,
            exchange_rate=exchange_rate,
            exchange_rate_date=exchange_rate_date,
            replaces=replaces,
            custom_fields=custom_fields,
            metadata=metadata,
        )

        invoice_create.additional_properties = d
        return invoice_create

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
