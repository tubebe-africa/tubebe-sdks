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

from ..models.purchase_kind import PurchaseKind, check_purchase_kind
from ..models.purchase_status import PurchaseStatus, check_purchase_status
from ..models.stock_receipt import StockReceipt, check_stock_receipt

if TYPE_CHECKING:
    from ..models.goods_failure import GoodsFailure
    from ..models.purchase_line import PurchaseLine
    from ..models.purchase_supplier import PurchaseSupplier
    from ..models.purchase_totals import PurchaseTotals


T = TypeVar("T", bound="Purchase")


@_attrs_define
class Purchase:
    """A sale another taxpayer reported to KRA as made to you (OSCU TrnsPurchaseSales), with your decision."""

    id: str
    object_: Literal["purchase"]
    status: PurchaseStatus
    """ As ImportedItemStatus, with `confirmed` and `rejected` as the KRA-accepted outcomes. """
    kind: PurchaseKind
    """ `credit_note`: the supplier's credit note (receipt type R). """
    supplier: PurchaseSupplier
    supplier_invoice_number: str
    sale_date: datetime.date | None
    payment_type: None | str
    """ KRA payment type code (S-01 4.7). """
    purchase_number: int | None
    """ Your purchase number on the solution (OSCU invcNo): set by the decision, never reused. """
    totals: PurchaseTotals
    lines: list[PurchaseLine]
    stock_receipt: StockReceipt
    """ The stock receipt an accepted approval or confirmation causes. Clients must tolerate unknown values.
    `pending`: not
    yet (undecided, or being sent). `received`: received into stock at the outlet mapped to your KRA branch (source
    system). `no_location`: no outlet is mapped to the KRA branch, so nothing was received (it is received once one
    is
    mapped). `refused`: the inventory could not receive it (see stock_receipt_reason; for example an outlet whose
    stock
    of record is an external system, a health product without its batch, a supplier credit note); record it by hand.
    `not_applicable`: cancelled, rejected or failed.
     """
    stock_receipt_reason: None | str
    failure: GoodsFailure | None
    decided_by: None | str
    decided_at: datetime.datetime | None
    created_at: datetime.datetime
    updated_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.goods_failure import GoodsFailure

        id = self.id

        object_ = self.object_

        status: str = self.status

        kind: str = self.kind

        supplier = self.supplier.to_dict()

        supplier_invoice_number = self.supplier_invoice_number

        sale_date: None | str
        if isinstance(self.sale_date, datetime.date):
            sale_date = self.sale_date.isoformat()
        else:
            sale_date = self.sale_date

        payment_type: None | str
        payment_type = self.payment_type

        purchase_number: int | None
        purchase_number = self.purchase_number

        totals = self.totals.to_dict()

        lines = []
        for lines_item_data in self.lines:
            lines_item = lines_item_data.to_dict()
            lines.append(lines_item)

        stock_receipt: str = self.stock_receipt

        stock_receipt_reason: None | str
        stock_receipt_reason = self.stock_receipt_reason

        failure: dict[str, Any] | None
        if isinstance(self.failure, GoodsFailure):
            failure = self.failure.to_dict()
        else:
            failure = self.failure

        decided_by: None | str
        decided_by = self.decided_by

        decided_at: None | str
        if isinstance(self.decided_at, datetime.datetime):
            decided_at = self.decided_at.isoformat()
        else:
            decided_at = self.decided_at

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "object": object_,
                "status": status,
                "kind": kind,
                "supplier": supplier,
                "supplier_invoice_number": supplier_invoice_number,
                "sale_date": sale_date,
                "payment_type": payment_type,
                "purchase_number": purchase_number,
                "totals": totals,
                "lines": lines,
                "stock_receipt": stock_receipt,
                "stock_receipt_reason": stock_receipt_reason,
                "failure": failure,
                "decided_by": decided_by,
                "decided_at": decided_at,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.goods_failure import GoodsFailure
        from ..models.purchase_line import PurchaseLine
        from ..models.purchase_supplier import PurchaseSupplier
        from ..models.purchase_totals import PurchaseTotals

        d = dict(src_dict)
        id = d.pop("id")

        object_ = cast(Literal["purchase"], d.pop("object"))
        if object_ != "purchase":
            raise ValueError(f"object must match const 'purchase', got '{object_}'")

        status = check_purchase_status(d.pop("status"))

        kind = check_purchase_kind(d.pop("kind"))

        supplier = PurchaseSupplier.from_dict(d.pop("supplier"))

        supplier_invoice_number = d.pop("supplier_invoice_number")

        def _parse_sale_date(data: object) -> datetime.date | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                sale_date_type_0 = datetime.date.fromisoformat(data)

                return sale_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None, data)

        sale_date = _parse_sale_date(d.pop("sale_date"))

        def _parse_payment_type(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        payment_type = _parse_payment_type(d.pop("payment_type"))

        def _parse_purchase_number(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        purchase_number = _parse_purchase_number(d.pop("purchase_number"))

        totals = PurchaseTotals.from_dict(d.pop("totals"))

        lines = []
        _lines = d.pop("lines")
        for lines_item_data in _lines:
            lines_item = PurchaseLine.from_dict(lines_item_data)

            lines.append(lines_item)

        stock_receipt = check_stock_receipt(d.pop("stock_receipt"))

        def _parse_stock_receipt_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        stock_receipt_reason = _parse_stock_receipt_reason(
            d.pop("stock_receipt_reason")
        )

        def _parse_failure(data: object) -> GoodsFailure | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                failure_type_0 = GoodsFailure.from_dict(data)

                return failure_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GoodsFailure | None, data)

        failure = _parse_failure(d.pop("failure"))

        def _parse_decided_by(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        decided_by = _parse_decided_by(d.pop("decided_by"))

        def _parse_decided_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                decided_at_type_0 = datetime.datetime.fromisoformat(data)

                return decided_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        decided_at = _parse_decided_at(d.pop("decided_at"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        purchase = cls(
            id=id,
            object_=object_,
            status=status,
            kind=kind,
            supplier=supplier,
            supplier_invoice_number=supplier_invoice_number,
            sale_date=sale_date,
            payment_type=payment_type,
            purchase_number=purchase_number,
            totals=totals,
            lines=lines,
            stock_receipt=stock_receipt,
            stock_receipt_reason=stock_receipt_reason,
            failure=failure,
            decided_by=decided_by,
            decided_at=decided_at,
            created_at=created_at,
            updated_at=updated_at,
        )

        purchase.additional_properties = d
        return purchase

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
