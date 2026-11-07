# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.delivery_create_lines_item_rejection_reason import (
    DeliveryCreateLinesItemRejectionReason,
    check_delivery_create_lines_item_rejection_reason,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.quantity import Quantity


T = TypeVar("T", bound="DeliveryCreateLinesItem")


@_attrs_define
class DeliveryCreateLinesItem:
    order_id: str
    line_id: str
    received_quantity: Quantity
    damaged_quantity: Quantity | Unset = UNSET
    rejection_reason: DeliveryCreateLinesItemRejectionReason | Unset = UNSET
    """ Why part of the line was refused (G23; UBL RejectReasonCode). """
    batch: str | Unset = UNSET
    """ The batch received. When the shipment declared batches for the order line it must be one of them
    (batch_not_in_shipment); omitted, a batch-tracked line takes the only batch shipped, and several are ambiguous
    (batch_required). A line received in several batches is one line per batch. """
    expiry_date: datetime.date | Unset = UNSET
    """ Needs batch; defaults to the shipment line's. """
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
        rejection_reason: DeliveryCreateLinesItemRejectionReason | Unset
        if isinstance(_rejection_reason, Unset):
            rejection_reason = UNSET
        else:
            rejection_reason = check_delivery_create_lines_item_rejection_reason(
                _rejection_reason
            )

        batch = d.pop("batch", UNSET)

        _expiry_date = d.pop("expiry_date", UNSET)
        expiry_date: datetime.date | Unset
        if isinstance(_expiry_date, Unset):
            expiry_date = UNSET
        else:
            expiry_date = datetime.date.fromisoformat(_expiry_date)

        delivery_create_lines_item = cls(
            order_id=order_id,
            line_id=line_id,
            received_quantity=received_quantity,
            damaged_quantity=damaged_quantity,
            rejection_reason=rejection_reason,
            batch=batch,
            expiry_date=expiry_date,
        )

        delivery_create_lines_item.additional_properties = d
        return delivery_create_lines_item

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
