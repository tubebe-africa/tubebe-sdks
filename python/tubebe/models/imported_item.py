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

from ..models.imported_item_kra_status import (
    ImportedItemKraStatus,
    check_imported_item_kra_status,
)
from ..models.imported_item_status import ImportedItemStatus, check_imported_item_status
from ..models.stock_receipt import StockReceipt, check_stock_receipt

if TYPE_CHECKING:
    from ..models.goods_failure import GoodsFailure


T = TypeVar("T", bound="ImportedItem")


@_attrs_define
class ImportedItem:
    """One customs import line KRA holds for you (OSCU ImportItem), with your decision."""

    id: str
    object_: Literal["imported_item"]
    status: ImportedItemStatus
    """ Tubebe's status. Clients must tolerate unknown values. `pending`: waiting for your decision. `sending`:
    decided, being
    sent to KRA (an unknown outcome is sent again with the same request, never changed). `approved`, `cancelled`:
    KRA
    accepted the decision. `failed`: KRA refused it (see failure; Tubebe's operators follow up).
     """
    kra_status: ImportedItemKraStatus
    """ KRA's import item status (S-01 4.16) at the last sync. """
    declaration_number: str
    declaration_date: datetime.date
    task_code: str
    item_sequence: int
    hs_code: str
    name: str
    origin_country: str
    export_country: str
    package_quantity: str
    """ Exact decimal. """
    package_unit: None | str
    quantity: str
    """ Exact decimal. """
    quantity_unit: None | str
    gross_weight: str
    """ Exact decimal. """
    net_weight: str
    """ Exact decimal. """
    supplier_name: str
    agent_name: str
    invoice_amount: str
    """ Exact decimal, in invoice_currency, as declared. """
    invoice_currency: str
    exchange_rate: str
    """ Exact decimal, as declared. """
    product_id: None | str
    """ The product it was approved to. """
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
    """ Why the stock receipt is no_location or refused (a code). """
    failure: GoodsFailure | None
    """ Status failed only. """
    decided_by: None | str
    """ The subject of the person or client that decided. """
    decided_at: datetime.datetime | None
    created_at: datetime.datetime
    updated_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.goods_failure import GoodsFailure

        id = self.id

        object_ = self.object_

        status: str = self.status

        kra_status: str = self.kra_status

        declaration_number = self.declaration_number

        declaration_date = self.declaration_date.isoformat()

        task_code = self.task_code

        item_sequence = self.item_sequence

        hs_code = self.hs_code

        name = self.name

        origin_country = self.origin_country

        export_country = self.export_country

        package_quantity = self.package_quantity

        package_unit: None | str
        package_unit = self.package_unit

        quantity = self.quantity

        quantity_unit: None | str
        quantity_unit = self.quantity_unit

        gross_weight = self.gross_weight

        net_weight = self.net_weight

        supplier_name = self.supplier_name

        agent_name = self.agent_name

        invoice_amount = self.invoice_amount

        invoice_currency = self.invoice_currency

        exchange_rate = self.exchange_rate

        product_id: None | str
        product_id = self.product_id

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
                "kra_status": kra_status,
                "declaration_number": declaration_number,
                "declaration_date": declaration_date,
                "task_code": task_code,
                "item_sequence": item_sequence,
                "hs_code": hs_code,
                "name": name,
                "origin_country": origin_country,
                "export_country": export_country,
                "package_quantity": package_quantity,
                "package_unit": package_unit,
                "quantity": quantity,
                "quantity_unit": quantity_unit,
                "gross_weight": gross_weight,
                "net_weight": net_weight,
                "supplier_name": supplier_name,
                "agent_name": agent_name,
                "invoice_amount": invoice_amount,
                "invoice_currency": invoice_currency,
                "exchange_rate": exchange_rate,
                "product_id": product_id,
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

        d = dict(src_dict)
        id = d.pop("id")

        object_ = cast(Literal["imported_item"], d.pop("object"))
        if object_ != "imported_item":
            raise ValueError(
                f"object must match const 'imported_item', got '{object_}'"
            )

        status = check_imported_item_status(d.pop("status"))

        kra_status = check_imported_item_kra_status(d.pop("kra_status"))

        declaration_number = d.pop("declaration_number")

        declaration_date = datetime.date.fromisoformat(d.pop("declaration_date"))

        task_code = d.pop("task_code")

        item_sequence = d.pop("item_sequence")

        hs_code = d.pop("hs_code")

        name = d.pop("name")

        origin_country = d.pop("origin_country")

        export_country = d.pop("export_country")

        package_quantity = d.pop("package_quantity")

        def _parse_package_unit(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        package_unit = _parse_package_unit(d.pop("package_unit"))

        quantity = d.pop("quantity")

        def _parse_quantity_unit(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        quantity_unit = _parse_quantity_unit(d.pop("quantity_unit"))

        gross_weight = d.pop("gross_weight")

        net_weight = d.pop("net_weight")

        supplier_name = d.pop("supplier_name")

        agent_name = d.pop("agent_name")

        invoice_amount = d.pop("invoice_amount")

        invoice_currency = d.pop("invoice_currency")

        exchange_rate = d.pop("exchange_rate")

        def _parse_product_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        product_id = _parse_product_id(d.pop("product_id"))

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

        imported_item = cls(
            id=id,
            object_=object_,
            status=status,
            kra_status=kra_status,
            declaration_number=declaration_number,
            declaration_date=declaration_date,
            task_code=task_code,
            item_sequence=item_sequence,
            hs_code=hs_code,
            name=name,
            origin_country=origin_country,
            export_country=export_country,
            package_quantity=package_quantity,
            package_unit=package_unit,
            quantity=quantity,
            quantity_unit=quantity_unit,
            gross_weight=gross_weight,
            net_weight=net_weight,
            supplier_name=supplier_name,
            agent_name=agent_name,
            invoice_amount=invoice_amount,
            invoice_currency=invoice_currency,
            exchange_rate=exchange_rate,
            product_id=product_id,
            stock_receipt=stock_receipt,
            stock_receipt_reason=stock_receipt_reason,
            failure=failure,
            decided_by=decided_by,
            decided_at=decided_at,
            created_at=created_at,
            updated_at=updated_at,
        )

        imported_item.additional_properties = d
        return imported_item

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
