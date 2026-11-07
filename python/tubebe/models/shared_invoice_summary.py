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

from ..models.shared_invoice_summary_grantor_role import (
    SharedInvoiceSummaryGrantorRole,
    check_shared_invoice_summary_grantor_role,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.money import Money
    from ..models.shared_credit_note import SharedCreditNote
    from ..models.shared_invoice_line import SharedInvoiceLine
    from ..models.shared_payment_status import SharedPaymentStatus


T = TypeVar("T", bound="SharedInvoiceSummary")


@_attrs_define
class SharedInvoiceSummary:
    """Invoice summary: numbers, dates, totals, status and eTIMS validation. lines only with the opt-in invoice_lines
    package (unit prices, CA-4); payment only with payment_status. Shared only when every trade the invoice bills is
    covered by the grant.

    """

    id: str
    object_: Literal["shared_invoice_summary"]
    number: None | str
    issue_date: datetime.date | None
    due_date: datetime.date | None
    currency: str
    subtotal: Money
    """ A monetary amount. `amount` is a decimal string, never a float. """
    tax_total: Money
    """ A monetary amount. `amount` is a decimal string, never a float. """
    total: Money
    """ A monetary amount. `amount` is a decimal string, never a float. """
    status: str
    etims_status: str
    etims_cu_invoice_number: None | str
    grantor_role: SharedInvoiceSummaryGrantorRole
    credit_notes: list[SharedCreditNote]
    lines: list[SharedInvoiceLine] | Unset = UNSET
    payment: SharedPaymentStatus | Unset = UNSET
    """ Payment status (opt-in package). Never destinations, payer contacts, checkout links or provider references.
    """

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        object_ = self.object_

        number: None | str
        number = self.number

        issue_date: None | str
        if isinstance(self.issue_date, datetime.date):
            issue_date = self.issue_date.isoformat()
        else:
            issue_date = self.issue_date

        due_date: None | str
        if isinstance(self.due_date, datetime.date):
            due_date = self.due_date.isoformat()
        else:
            due_date = self.due_date

        currency = self.currency

        subtotal = self.subtotal.to_dict()

        tax_total = self.tax_total.to_dict()

        total = self.total.to_dict()

        status = self.status

        etims_status = self.etims_status

        etims_cu_invoice_number: None | str
        etims_cu_invoice_number = self.etims_cu_invoice_number

        grantor_role: str = self.grantor_role

        credit_notes = []
        for credit_notes_item_data in self.credit_notes:
            credit_notes_item = credit_notes_item_data.to_dict()
            credit_notes.append(credit_notes_item)

        lines: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.lines, Unset):
            lines = []
            for lines_item_data in self.lines:
                lines_item = lines_item_data.to_dict()
                lines.append(lines_item)

        payment: dict[str, Any] | Unset = UNSET
        if not isinstance(self.payment, Unset):
            payment = self.payment.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "object": object_,
                "number": number,
                "issue_date": issue_date,
                "due_date": due_date,
                "currency": currency,
                "subtotal": subtotal,
                "tax_total": tax_total,
                "total": total,
                "status": status,
                "etims_status": etims_status,
                "etims_cu_invoice_number": etims_cu_invoice_number,
                "grantor_role": grantor_role,
                "credit_notes": credit_notes,
            }
        )
        if lines is not UNSET:
            field_dict["lines"] = lines
        if payment is not UNSET:
            field_dict["payment"] = payment

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.money import Money
        from ..models.shared_credit_note import SharedCreditNote
        from ..models.shared_invoice_line import SharedInvoiceLine
        from ..models.shared_payment_status import SharedPaymentStatus

        d = dict(src_dict)
        id = d.pop("id")

        object_ = cast(Literal["shared_invoice_summary"], d.pop("object"))
        if object_ != "shared_invoice_summary":
            raise ValueError(
                f"object must match const 'shared_invoice_summary', got '{object_}'"
            )

        def _parse_number(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        number = _parse_number(d.pop("number"))

        def _parse_issue_date(data: object) -> datetime.date | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                issue_date_type_0 = datetime.date.fromisoformat(data)

                return issue_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None, data)

        issue_date = _parse_issue_date(d.pop("issue_date"))

        def _parse_due_date(data: object) -> datetime.date | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                due_date_type_0 = datetime.date.fromisoformat(data)

                return due_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None, data)

        due_date = _parse_due_date(d.pop("due_date"))

        currency = d.pop("currency")

        subtotal = Money.from_dict(d.pop("subtotal"))

        tax_total = Money.from_dict(d.pop("tax_total"))

        total = Money.from_dict(d.pop("total"))

        status = d.pop("status")

        etims_status = d.pop("etims_status")

        def _parse_etims_cu_invoice_number(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        etims_cu_invoice_number = _parse_etims_cu_invoice_number(
            d.pop("etims_cu_invoice_number")
        )

        grantor_role = check_shared_invoice_summary_grantor_role(d.pop("grantor_role"))

        credit_notes = []
        _credit_notes = d.pop("credit_notes")
        for credit_notes_item_data in _credit_notes:
            credit_notes_item = SharedCreditNote.from_dict(credit_notes_item_data)

            credit_notes.append(credit_notes_item)

        _lines = d.pop("lines", UNSET)
        lines: list[SharedInvoiceLine] | Unset = UNSET
        if _lines is not UNSET:
            lines = []
            for lines_item_data in _lines:
                lines_item = SharedInvoiceLine.from_dict(lines_item_data)

                lines.append(lines_item)

        _payment = d.pop("payment", UNSET)
        payment: SharedPaymentStatus | Unset
        if isinstance(_payment, Unset):
            payment = UNSET
        else:
            payment = SharedPaymentStatus.from_dict(_payment)

        shared_invoice_summary = cls(
            id=id,
            object_=object_,
            number=number,
            issue_date=issue_date,
            due_date=due_date,
            currency=currency,
            subtotal=subtotal,
            tax_total=tax_total,
            total=total,
            status=status,
            etims_status=etims_status,
            etims_cu_invoice_number=etims_cu_invoice_number,
            grantor_role=grantor_role,
            credit_notes=credit_notes,
            lines=lines,
            payment=payment,
        )

        return shared_invoice_summary
