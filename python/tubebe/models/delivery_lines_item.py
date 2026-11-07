# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.delivery_lines_item_rejection_reason import (
    DeliveryLinesItemRejectionReason,
    check_delivery_lines_item_rejection_reason,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.quantity import Quantity


T = TypeVar("T", bound="DeliveryLinesItem")


@_attrs_define
class DeliveryLinesItem:
    order_id: str
    line_id: str
    received_quantity: Quantity
    damaged_quantity: Quantity | Unset = UNSET
    rejection_reason: DeliveryLinesItemRejectionReason | Unset = UNSET
    """ Why part of the line was refused (G23; UBL RejectReasonCode). """
    batch: str | Unset = UNSET
    """ The batch received (PPB batch level). """
    expiry_date: datetime.date | Unset = UNSET
    product_id: str | Unset = UNSET
    """ From the shipment line, when the shipment declared its lines. """
    gtin: str | Unset = UNSET
    """ The product's GTIN-14, from the shipment line of the batch. """
    shipped_quantity: Quantity | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        order_id = self.order_id

        line_id = self.line_id

        received_quantity = self.received_quantity.to_dict()

        damaged_quantity: dict[str, Any] | Unset = UNSET
        if not isinstance(self.damaged_quantity, Unset):
            damaged_quantity = self.damaged_quantity.to_dict()

        rejection_reason: str | Unset = UNSET
        if not isinstance(self.rejection_reason, Unset):
            rejection_reason = self.rejection_reason

        batch = self.batch

        expiry_date: str | Unset = UNSET
        if not isinstance(self.expiry_date, Unset):
            expiry_date = self.expiry_date.isoformat()

        product_id = self.product_id

        gtin = self.gtin

        shipped_quantity: dict[str, Any] | Unset = UNSET
        if not isinstance(self.shipped_quantity, Unset):
            shipped_quantity = self.shipped_quantity.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "order_id": order_id,
                "line_id": line_id,
                "received_quantity": received_quantity,
            }
        )
        if damaged_quantity is not UNSET:
            field_dict["damaged_quantity"] = damaged_quantity
        if rejection_reason is not UNSET:
            field_dict["rejection_reason"] = rejection_reason
        if batch is not UNSET:
            field_dict["batch"] = batch
        if expiry_date is not UNSET:
            field_dict["expiry_date"] = expiry_date
        if product_id is not UNSET:
            field_dict["product_id"] = product_id
        if gtin is not UNSET:
            field_dict["gtin"] = gtin
        if shipped_quantity is not UNSET:
            field_dict["shipped_quantity"] = shipped_quantity

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.quantity import Quantity

        d = dict(src_dict)
        order_id = d.pop("order_id")

        line_id = d.pop("line_id")

        received_quantity = Quantity.from_dict(d.pop("received_quantity"))

        _damaged_quantity = d.pop("damaged_quantity", UNSET)
        damaged_quantity: Quantity | Unset
        if isinstance(_damaged_quantity, Unset):
            damaged_quantity = UNSET
        else:
            damaged_quantity = Quantity.from_dict(_damaged_quantity)

        _rejection_reason = d.pop("rejection_reason", UNSET)
        rejection_reason: DeliveryLinesItemRejectionReason | Unset
        if isinstance(_rejection_reason, Unset):
            rejection_reason = UNSET
        else:
            rejection_reason = check_delivery_lines_item_rejection_reason(
                _rejection_reason
            )

        batch = d.pop("batch", UNSET)

        _expiry_date = d.pop("expiry_date", UNSET)
        expiry_date: datetime.date | Unset
        if isinstance(_expiry_date, Unset):
            expiry_date = UNSET
        else:
            expiry_date = datetime.date.fromisoformat(_expiry_date)

        product_id = d.pop("product_id", UNSET)

        gtin = d.pop("gtin", UNSET)

        _shipped_quantity = d.pop("shipped_quantity", UNSET)
        shipped_quantity: Quantity | Unset
        if isinstance(_shipped_quantity, Unset):
            shipped_quantity = UNSET
        else:
            shipped_quantity = Quantity.from_dict(_shipped_quantity)

        delivery_lines_item = cls(
            order_id=order_id,
            line_id=line_id,
            received_quantity=received_quantity,
            damaged_quantity=damaged_quantity,
            rejection_reason=rejection_reason,
            batch=batch,
            expiry_date=expiry_date,
            product_id=product_id,
            gtin=gtin,
            shipped_quantity=shipped_quantity,
        )

        delivery_lines_item.additional_properties = d
        return delivery_lines_item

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
