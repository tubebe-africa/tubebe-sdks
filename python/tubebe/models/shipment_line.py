# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.quantity import Quantity


T = TypeVar("T", bound="ShipmentLine")


@_attrs_define
class ShipmentLine:
    order_id: str
    line_id: str
    product_id: str
    quantity: Quantity
    gtin: str | Unset = UNSET
    """ The product's GTIN-14, when it has one. """
    batch_tracked: bool | Unset = UNSET
    """ True for a health product: the line carries a GS1 batch and expiry, and a delivery names the batch it
    received when several were shipped. """
    batch: str | Unset = UNSET
    """ Batch or lot number. """
    expiry_date: datetime.date | Unset = UNSET
    received_quantity: Quantity | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        order_id = self.order_id

        line_id = self.line_id

        product_id = self.product_id

        quantity = self.quantity.to_dict()

        gtin = self.gtin

        batch_tracked = self.batch_tracked

        batch = self.batch

        expiry_date: str | Unset = UNSET
        if not isinstance(self.expiry_date, Unset):
            expiry_date = self.expiry_date.isoformat()

        received_quantity: dict[str, Any] | Unset = UNSET
        if not isinstance(self.received_quantity, Unset):
            received_quantity = self.received_quantity.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "order_id": order_id,
                "line_id": line_id,
                "product_id": product_id,
                "quantity": quantity,
            }
        )
        if gtin is not UNSET:
            field_dict["gtin"] = gtin
        if batch_tracked is not UNSET:
            field_dict["batch_tracked"] = batch_tracked
        if batch is not UNSET:
            field_dict["batch"] = batch
        if expiry_date is not UNSET:
            field_dict["expiry_date"] = expiry_date
        if received_quantity is not UNSET:
            field_dict["received_quantity"] = received_quantity

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.quantity import Quantity

        d = dict(src_dict)
        order_id = d.pop("order_id")

        line_id = d.pop("line_id")

        product_id = d.pop("product_id")

        quantity = Quantity.from_dict(d.pop("quantity"))

        gtin = d.pop("gtin", UNSET)

        batch_tracked = d.pop("batch_tracked", UNSET)

        batch = d.pop("batch", UNSET)

        _expiry_date = d.pop("expiry_date", UNSET)
        expiry_date: datetime.date | Unset
        if isinstance(_expiry_date, Unset):
            expiry_date = UNSET
        else:
            expiry_date = datetime.date.fromisoformat(_expiry_date)

        _received_quantity = d.pop("received_quantity", UNSET)
        received_quantity: Quantity | Unset
        if isinstance(_received_quantity, Unset):
            received_quantity = UNSET
        else:
            received_quantity = Quantity.from_dict(_received_quantity)

        shipment_line = cls(
            order_id=order_id,
            line_id=line_id,
            product_id=product_id,
            quantity=quantity,
            gtin=gtin,
            batch_tracked=batch_tracked,
            batch=batch,
            expiry_date=expiry_date,
            received_quantity=received_quantity,
        )

        shipment_line.additional_properties = d
        return shipment_line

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
