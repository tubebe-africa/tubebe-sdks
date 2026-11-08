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

from ..models.billing_document_kind import (
    BillingDocumentKind,
    check_billing_document_kind,
)
from ..models.billing_document_status import (
    BillingDocumentStatus,
    check_billing_document_status,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.billing_document_group import BillingDocumentGroup
    from ..models.billing_document_line import BillingDocumentLine
    from ..models.method_total import MethodTotal
    from ..models.money import Money


T = TypeVar("T", bound="BillingDocument")


@_attrs_define
class BillingDocument:
    """The charge breakdown behind one Tubebe invoice to you: a monthly close of an EAT month, or a threshold close when
    accrued fees reached your threshold. It is not an invoice and has no legal status of its own: once issued,
    invoice_id is the one money-module invoice it breaks down (Tubebe the seller, you the buyer; its eTIMS status is the
    invoice's).

    """

    id: str
    object_: Literal["billing_document"]
    billing_account_id: str
    organization_id: str
    account_version: int
    """ The billing account version it was closed under. """
    kind: BillingDocumentKind
    status: BillingDocumentStatus
    """ closed: the breakdown is final; issued: its invoice exists. Clients must tolerate new values. """
    period: str
    """ The EAT month (YYYY-MM). """
    sequence: int
    """ Monthly 0; threshold documents of a month 1, 2, ... """
    period_time_zone: Literal["Africa/Nairobi"]
    period_start: datetime.datetime
    """ The month start: 00:00 EAT on its first day. """
    period_end: datetime.datetime
    """ Monthly: the month end; threshold: when it was closed. """
    charges_before: datetime.datetime
    """ Every charge on it occurred before this. """
    currency: str
    charge_count: int
    net: Money
    """ A monetary amount. `amount` is a decimal string, never a float. """
    tax: Money
    """ A monetary amount. `amount` is a decimal string, never a float. """
    total: Money
    """ A monetary amount. `amount` is a decimal string, never a float. """
    totals_by_method: list[MethodTotal]
    """ The method mix: the totals per funding method. """
    summary: list[BillingDocumentGroup]
    """ The charges by fee and rate: the lines of the invoice. """
    invoice_id: None | str
    """ Once issued: the invoice (GET /invoices/{invoice_id}). """
    invoice_total: Money | None
    """ The invoice total as invoiced (its VAT is computed per invoice line). """
    invoice_tax: Money | None
    closed_at: datetime.datetime
    issued_at: datetime.datetime | None
    lines: list[BillingDocumentLine] | Unset = UNSET
    """ Every charge (GET /billing/documents/{id} only). """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.money import Money

        id = self.id

        object_ = self.object_

        billing_account_id = self.billing_account_id

        organization_id = self.organization_id

        account_version = self.account_version

        kind: str = self.kind

        status: str = self.status

        period = self.period

        sequence = self.sequence

        period_time_zone = self.period_time_zone

        period_start = self.period_start.isoformat()

        period_end = self.period_end.isoformat()

        charges_before = self.charges_before.isoformat()

        currency = self.currency

        charge_count = self.charge_count

        net = self.net.to_dict()

        tax = self.tax.to_dict()

        total = self.total.to_dict()

        totals_by_method = []
        for totals_by_method_item_data in self.totals_by_method:
            totals_by_method_item = totals_by_method_item_data.to_dict()
            totals_by_method.append(totals_by_method_item)

        summary = []
        for summary_item_data in self.summary:
            summary_item = summary_item_data.to_dict()
            summary.append(summary_item)

        invoice_id: None | str
        invoice_id = self.invoice_id

        invoice_total: dict[str, Any] | None
        if isinstance(self.invoice_total, Money):
            invoice_total = self.invoice_total.to_dict()
        else:
            invoice_total = self.invoice_total

        invoice_tax: dict[str, Any] | None
        if isinstance(self.invoice_tax, Money):
            invoice_tax = self.invoice_tax.to_dict()
        else:
            invoice_tax = self.invoice_tax

        closed_at = self.closed_at.isoformat()

        issued_at: None | str
        if isinstance(self.issued_at, datetime.datetime):
            issued_at = self.issued_at.isoformat()
        else:
            issued_at = self.issued_at

        lines: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.lines, Unset):
            lines = []
            for lines_item_data in self.lines:
                lines_item = lines_item_data.to_dict()
                lines.append(lines_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "object": object_,
                "billing_account_id": billing_account_id,
                "organization_id": organization_id,
                "account_version": account_version,
                "kind": kind,
                "status": status,
                "period": period,
                "sequence": sequence,
                "period_time_zone": period_time_zone,
                "period_start": period_start,
                "period_end": period_end,
                "charges_before": charges_before,
                "currency": currency,
                "charge_count": charge_count,
                "net": net,
                "tax": tax,
                "total": total,
                "totals_by_method": totals_by_method,
                "summary": summary,
                "invoice_id": invoice_id,
                "invoice_total": invoice_total,
                "invoice_tax": invoice_tax,
                "closed_at": closed_at,
                "issued_at": issued_at,
            }
        )
        if lines is not UNSET:
            field_dict["lines"] = lines

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.billing_document_group import (
            BillingDocumentGroup,
        )
        from ..models.billing_document_line import BillingDocumentLine
        from ..models.method_total import MethodTotal
        from ..models.money import Money

        d = dict(src_dict)
        id = d.pop("id")

        object_ = cast(Literal["billing_document"], d.pop("object"))
        if object_ != "billing_document":
            raise ValueError(
                f"object must match const 'billing_document', got '{object_}'"
            )

        billing_account_id = d.pop("billing_account_id")

        organization_id = d.pop("organization_id")

        account_version = d.pop("account_version")

        kind = check_billing_document_kind(d.pop("kind"))

        status = check_billing_document_status(d.pop("status"))

        period = d.pop("period")

        sequence = d.pop("sequence")

        period_time_zone = cast(Literal["Africa/Nairobi"], d.pop("period_time_zone"))
        if period_time_zone != "Africa/Nairobi":
            raise ValueError(
                f"period_time_zone must match const 'Africa/Nairobi', got '{period_time_zone}'"
            )

        period_start = datetime.datetime.fromisoformat(d.pop("period_start"))

        period_end = datetime.datetime.fromisoformat(d.pop("period_end"))

        charges_before = datetime.datetime.fromisoformat(d.pop("charges_before"))

        currency = d.pop("currency")

        charge_count = d.pop("charge_count")

        net = Money.from_dict(d.pop("net"))

        tax = Money.from_dict(d.pop("tax"))

        total = Money.from_dict(d.pop("total"))

        totals_by_method = []
        _totals_by_method = d.pop("totals_by_method")
        for totals_by_method_item_data in _totals_by_method:
            totals_by_method_item = MethodTotal.from_dict(totals_by_method_item_data)

            totals_by_method.append(totals_by_method_item)

        summary = []
        _summary = d.pop("summary")
        for summary_item_data in _summary:
            summary_item = BillingDocumentGroup.from_dict(summary_item_data)

            summary.append(summary_item)

        def _parse_invoice_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        invoice_id = _parse_invoice_id(d.pop("invoice_id"))

        def _parse_invoice_total(data: object) -> Money | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                invoice_total_type_0 = Money.from_dict(data)

                return invoice_total_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Money | None, data)

        invoice_total = _parse_invoice_total(d.pop("invoice_total"))

        def _parse_invoice_tax(data: object) -> Money | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                invoice_tax_type_0 = Money.from_dict(data)

                return invoice_tax_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Money | None, data)

        invoice_tax = _parse_invoice_tax(d.pop("invoice_tax"))

        closed_at = datetime.datetime.fromisoformat(d.pop("closed_at"))

        def _parse_issued_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                issued_at_type_0 = datetime.datetime.fromisoformat(data)

                return issued_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        issued_at = _parse_issued_at(d.pop("issued_at"))

        _lines = d.pop("lines", UNSET)
        lines: list[BillingDocumentLine] | Unset = UNSET
        if _lines is not UNSET:
            lines = []
            for lines_item_data in _lines:
                lines_item = BillingDocumentLine.from_dict(lines_item_data)

                lines.append(lines_item)

        billing_document = cls(
            id=id,
            object_=object_,
            billing_account_id=billing_account_id,
            organization_id=organization_id,
            account_version=account_version,
            kind=kind,
            status=status,
            period=period,
            sequence=sequence,
            period_time_zone=period_time_zone,
            period_start=period_start,
            period_end=period_end,
            charges_before=charges_before,
            currency=currency,
            charge_count=charge_count,
            net=net,
            tax=tax,
            total=total,
            totals_by_method=totals_by_method,
            summary=summary,
            invoice_id=invoice_id,
            invoice_total=invoice_total,
            invoice_tax=invoice_tax,
            closed_at=closed_at,
            issued_at=issued_at,
            lines=lines,
        )

        billing_document.additional_properties = d
        return billing_document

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
