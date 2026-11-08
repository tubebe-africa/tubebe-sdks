# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.stock_movement_create_direction import (
    StockMovementCreateDirection,
    check_stock_movement_create_direction,
)
from ..models.stock_movement_create_reason import (
    StockMovementCreateReason,
    check_stock_movement_create_reason,
)
from ..models.stock_movement_create_source import (
    StockMovementCreateSource,
    check_stock_movement_create_source,
)
from ..models.stock_movement_create_type import (
    StockMovementCreateType,
    check_stock_movement_create_type,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.quantity import Quantity
    from ..models.source_values_input import SourceValuesInput


T = TypeVar("T", bound="StockMovementCreate")


@_attrs_define
class StockMovementCreate:
    location_id: str
    product_id: str
    type_: StockMovementCreateType
    """ Transfers use POST /inventory/transfers. """
    quantity: Quantity
    operation_id: str
    direction: StockMovementCreateDirection | Unset = UNSET
    """ Required for adjustment, not allowed otherwise. """
    reason: StockMovementCreateReason | Unset = UNSET
    """ Required for adjustment. """
    device_id: str | Unset = UNSET
    source: StockMovementCreateSource | Unset = "api"
    reference: str | Unset = UNSET
    note: str | Unset = UNSET
    occurred_at: datetime.datetime | Unset = UNSET
    """ Defaults to now; at most 5 minutes in the future. """
    order_id: str | Unset = UNSET
    """ Receipts only: the purchase order this stock arrived on. Settles up to this quantity of the order's incoming
    stock; any excess is ordinary stock. """
    batch: str | Unset = UNSET
    """ The batch (lot). For a health product, required with expiry_date on every type but count, as a GS1 AI (10)
    value (1 to 20 characters of set 82). A recalled batch received, sold or released raises a recalled_batch
    exception. """
    expiry_date: datetime.date | Unset = UNSET
    """ The batch's expiry; needs batch. """
    source_values: SourceValuesInput | Unset = UNSET
    """ What the source system said, sent by a connector beside the canonical fields. Needs the Tubebe-Connection
    header naming the connection that relays it (422 needs_tubebe_connection); while connector_kit_enabled is off
    for your organisation it is refused as unknown_field. At least one value (at_least_one_value). """

    def to_dict(self) -> dict[str, Any]:
        location_id = self.location_id

        product_id = self.product_id

        type_: str = self.type_

        quantity = self.quantity.to_dict()

        operation_id = self.operation_id

        direction: str | Unset = UNSET
        if not isinstance(self.direction, Unset):
            direction = self.direction

        reason: str | Unset = UNSET
        if not isinstance(self.reason, Unset):
            reason = self.reason

        device_id = self.device_id

        source: str | Unset = UNSET
        if not isinstance(self.source, Unset):
            source = self.source

        reference = self.reference

        note = self.note

        occurred_at: str | Unset = UNSET
        if not isinstance(self.occurred_at, Unset):
            occurred_at = self.occurred_at.isoformat()

        order_id = self.order_id

        batch = self.batch

        expiry_date: str | Unset = UNSET
        if not isinstance(self.expiry_date, Unset):
            expiry_date = self.expiry_date.isoformat()

        source_values: dict[str, Any] | Unset = UNSET
        if not isinstance(self.source_values, Unset):
            source_values = self.source_values.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "location_id": location_id,
                "product_id": product_id,
                "type": type_,
                "quantity": quantity,
                "operation_id": operation_id,
            }
        )
        if direction is not UNSET:
            field_dict["direction"] = direction
        if reason is not UNSET:
            field_dict["reason"] = reason
        if device_id is not UNSET:
            field_dict["device_id"] = device_id
        if source is not UNSET:
            field_dict["source"] = source
        if reference is not UNSET:
            field_dict["reference"] = reference
        if note is not UNSET:
            field_dict["note"] = note
        if occurred_at is not UNSET:
            field_dict["occurred_at"] = occurred_at
        if order_id is not UNSET:
            field_dict["order_id"] = order_id
        if batch is not UNSET:
            field_dict["batch"] = batch
        if expiry_date is not UNSET:
            field_dict["expiry_date"] = expiry_date
        if source_values is not UNSET:
            field_dict["source_values"] = source_values

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.quantity import Quantity
        from ..models.source_values_input import SourceValuesInput

        d = dict(src_dict)
        location_id = d.pop("location_id")

        product_id = d.pop("product_id")

        type_ = check_stock_movement_create_type(d.pop("type"))

        quantity = Quantity.from_dict(d.pop("quantity"))

        operation_id = d.pop("operation_id")

        _direction = d.pop("direction", UNSET)
        direction: StockMovementCreateDirection | Unset
        if isinstance(_direction, Unset):
            direction = UNSET
        else:
            direction = check_stock_movement_create_direction(_direction)

        _reason = d.pop("reason", UNSET)
        reason: StockMovementCreateReason | Unset
        if isinstance(_reason, Unset):
            reason = UNSET
        else:
            reason = check_stock_movement_create_reason(_reason)

        device_id = d.pop("device_id", UNSET)

        _source = d.pop("source", UNSET)
        source: StockMovementCreateSource | Unset
        if isinstance(_source, Unset):
            source = UNSET
        else:
            source = check_stock_movement_create_source(_source)

        reference = d.pop("reference", UNSET)

        note = d.pop("note", UNSET)

        _occurred_at = d.pop("occurred_at", UNSET)
        occurred_at: datetime.datetime | Unset
        if isinstance(_occurred_at, Unset):
            occurred_at = UNSET
        else:
            occurred_at = datetime.datetime.fromisoformat(_occurred_at)

        order_id = d.pop("order_id", UNSET)

        batch = d.pop("batch", UNSET)

        _expiry_date = d.pop("expiry_date", UNSET)
        expiry_date: datetime.date | Unset
        if isinstance(_expiry_date, Unset):
            expiry_date = UNSET
        else:
            expiry_date = datetime.date.fromisoformat(_expiry_date)

        _source_values = d.pop("source_values", UNSET)
        source_values: SourceValuesInput | Unset
        if isinstance(_source_values, Unset):
            source_values = UNSET
        else:
            source_values = SourceValuesInput.from_dict(_source_values)

        stock_movement_create = cls(
            location_id=location_id,
            product_id=product_id,
            type_=type_,
            quantity=quantity,
            operation_id=operation_id,
            direction=direction,
            reason=reason,
            device_id=device_id,
            source=source,
            reference=reference,
            note=note,
            occurred_at=occurred_at,
            order_id=order_id,
            batch=batch,
            expiry_date=expiry_date,
            source_values=source_values,
        )

        return stock_movement_create
