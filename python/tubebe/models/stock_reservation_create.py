# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.stock_reservation_create_channel import (
    StockReservationCreateChannel,
    check_stock_reservation_create_channel,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.quantity import Quantity


T = TypeVar("T", bound="StockReservationCreate")


@_attrs_define
class StockReservationCreate:
    location_id: str
    product_id: str
    quantity: Quantity
    channel: StockReservationCreateChannel
    """ Where the order was taken. storefront is an online sale to consumers: a medicine, alcohol or tobacco product
    is refused there (422 category_not_permitted on product_id; the central category rules); pos (a licensed
    counter) and the business channels are not. """
    operation_id: str
    reference: str | Unset = UNSET
    order_id: str | Unset = UNSET
    expires_at: datetime.datetime | Unset = UNSET
    """ After this the remaining quantity is released automatically (within about a minute). """

    def to_dict(self) -> dict[str, Any]:
        location_id = self.location_id

        product_id = self.product_id

        quantity = self.quantity.to_dict()

        channel: str = self.channel

        operation_id = self.operation_id

        reference = self.reference

        order_id = self.order_id

        expires_at: str | Unset = UNSET
        if not isinstance(self.expires_at, Unset):
            expires_at = self.expires_at.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "location_id": location_id,
                "product_id": product_id,
                "quantity": quantity,
                "channel": channel,
                "operation_id": operation_id,
            }
        )
        if reference is not UNSET:
            field_dict["reference"] = reference
        if order_id is not UNSET:
            field_dict["order_id"] = order_id
        if expires_at is not UNSET:
            field_dict["expires_at"] = expires_at

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.quantity import Quantity

        d = dict(src_dict)
        location_id = d.pop("location_id")

        product_id = d.pop("product_id")

        quantity = Quantity.from_dict(d.pop("quantity"))

        channel = check_stock_reservation_create_channel(d.pop("channel"))

        operation_id = d.pop("operation_id")

        reference = d.pop("reference", UNSET)

        order_id = d.pop("order_id", UNSET)

        _expires_at = d.pop("expires_at", UNSET)
        expires_at: datetime.datetime | Unset
        if isinstance(_expires_at, Unset):
            expires_at = UNSET
        else:
            expires_at = datetime.datetime.fromisoformat(_expires_at)

        stock_reservation_create = cls(
            location_id=location_id,
            product_id=product_id,
            quantity=quantity,
            channel=channel,
            operation_id=operation_id,
            reference=reference,
            order_id=order_id,
            expires_at=expires_at,
        )

        return stock_reservation_create
