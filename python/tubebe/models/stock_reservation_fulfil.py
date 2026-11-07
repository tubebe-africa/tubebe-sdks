# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.quantity import Quantity


T = TypeVar("T", bound="StockReservationFulfil")


@_attrs_define
class StockReservationFulfil:
    operation_id: str
    """ Of the sale movement recorded. """
    quantity: Quantity | Unset = UNSET
    device_id: str | Unset = UNSET
    reference: str | Unset = UNSET
    occurred_at: datetime.datetime | Unset = UNSET
    batch: str | Unset = UNSET
    """ The batch sold; required with expiry_date for a health product. """
    expiry_date: datetime.date | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        operation_id = self.operation_id

        quantity: dict[str, Any] | Unset = UNSET
        if not isinstance(self.quantity, Unset):
            quantity = self.quantity.to_dict()

        device_id = self.device_id

        reference = self.reference

        occurred_at: str | Unset = UNSET
        if not isinstance(self.occurred_at, Unset):
            occurred_at = self.occurred_at.isoformat()

        batch = self.batch

        expiry_date: str | Unset = UNSET
        if not isinstance(self.expiry_date, Unset):
            expiry_date = self.expiry_date.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "operation_id": operation_id,
            }
        )
        if quantity is not UNSET:
            field_dict["quantity"] = quantity
        if device_id is not UNSET:
            field_dict["device_id"] = device_id
        if reference is not UNSET:
            field_dict["reference"] = reference
        if occurred_at is not UNSET:
            field_dict["occurred_at"] = occurred_at
        if batch is not UNSET:
            field_dict["batch"] = batch
        if expiry_date is not UNSET:
            field_dict["expiry_date"] = expiry_date

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.quantity import Quantity

        d = dict(src_dict)
        operation_id = d.pop("operation_id")

        _quantity = d.pop("quantity", UNSET)
        quantity: Quantity | Unset
        if isinstance(_quantity, Unset):
            quantity = UNSET
        else:
            quantity = Quantity.from_dict(_quantity)

        device_id = d.pop("device_id", UNSET)

        reference = d.pop("reference", UNSET)

        _occurred_at = d.pop("occurred_at", UNSET)
        occurred_at: datetime.datetime | Unset
        if isinstance(_occurred_at, Unset):
            occurred_at = UNSET
        else:
            occurred_at = datetime.datetime.fromisoformat(_occurred_at)

        batch = d.pop("batch", UNSET)

        _expiry_date = d.pop("expiry_date", UNSET)
        expiry_date: datetime.date | Unset
        if isinstance(_expiry_date, Unset):
            expiry_date = UNSET
        else:
            expiry_date = datetime.date.fromisoformat(_expiry_date)

        stock_reservation_fulfil = cls(
            operation_id=operation_id,
            quantity=quantity,
            device_id=device_id,
            reference=reference,
            occurred_at=occurred_at,
            batch=batch,
            expiry_date=expiry_date,
        )

        return stock_reservation_fulfil
