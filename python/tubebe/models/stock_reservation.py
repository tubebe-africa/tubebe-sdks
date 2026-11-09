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

from ..models.stock_reservation_channel import (
    StockReservationChannel,
    check_stock_reservation_channel,
)
from ..models.stock_reservation_status import (
    StockReservationStatus,
    check_stock_reservation_status,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.object_origin import ObjectOrigin
    from ..models.quantity import Quantity


T = TypeVar("T", bound="StockReservation")


@_attrs_define
class StockReservation:
    """Available stock held for an order taken in another channel. Creating one raises `reserved` (refused when not enough
    is available); fulfilling records a sale that lowers on hand and reserved together; releasing or expiry gives back
    what remains.

    """

    id: str
    object_: Literal["stock_reservation"]
    stock_item_id: str
    location_id: str
    product_id: str
    quantity: Quantity
    fulfilled: str
    released: str
    remaining: str
    status: StockReservationStatus
    channel: StockReservationChannel
    operation_id: str
    created_at: datetime.datetime
    updated_at: datetime.datetime
    reference: None | str | Unset = UNSET
    order_id: None | str | Unset = UNSET
    order_line_id: None | str | Unset = UNSET
    """ The order line this reservation holds stock for: set when an acceptance reserves its accepted lines
    (follows_order); null for a reservation you make yourself. """
    trade_id: None | str | Unset = UNSET
    origin: ObjectOrigin | Unset = UNSET
    """ Which of your connections created this object: set when the write sent the `Tubebe-Connection` header. Shown
    to the connection's own organisation only (never to a counterparty); absent otherwise. """
    follows_order: bool | Unset = UNSET
    """ Made when the order was accepted (reserve_from_location_id, or automatic acceptance): what remains is
    released automatically if the order is cancelled or its remainder closed. Dispatching a shipment of the order
    from this outlet fulfils it by despatch line, at most what remains (only where Tubebe is the outlet's stock of
    record): nothing you fulfilled yourself is consumed twice. """
    expires_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        object_ = self.object_

        stock_item_id = self.stock_item_id

        location_id = self.location_id

        product_id = self.product_id

        quantity = self.quantity.to_dict()

        fulfilled = self.fulfilled

        released = self.released

        remaining = self.remaining

        status: str = self.status

        channel: str = self.channel

        operation_id = self.operation_id

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        reference: None | str | Unset
        if isinstance(self.reference, Unset):
            reference = UNSET
        else:
            reference = self.reference

        order_id: None | str | Unset
        if isinstance(self.order_id, Unset):
            order_id = UNSET
        else:
            order_id = self.order_id

        order_line_id: None | str | Unset
        if isinstance(self.order_line_id, Unset):
            order_line_id = UNSET
        else:
            order_line_id = self.order_line_id

        trade_id: None | str | Unset
        if isinstance(self.trade_id, Unset):
            trade_id = UNSET
        else:
            trade_id = self.trade_id

        origin: dict[str, Any] | Unset = UNSET
        if not isinstance(self.origin, Unset):
            origin = self.origin.to_dict()

        follows_order = self.follows_order

        expires_at: None | str | Unset
        if isinstance(self.expires_at, Unset):
            expires_at = UNSET
        elif isinstance(self.expires_at, datetime.datetime):
            expires_at = self.expires_at.isoformat()
        else:
            expires_at = self.expires_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "object": object_,
                "stock_item_id": stock_item_id,
                "location_id": location_id,
                "product_id": product_id,
                "quantity": quantity,
                "fulfilled": fulfilled,
                "released": released,
                "remaining": remaining,
                "status": status,
                "channel": channel,
                "operation_id": operation_id,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )
        if reference is not UNSET:
            field_dict["reference"] = reference
        if order_id is not UNSET:
            field_dict["order_id"] = order_id
        if order_line_id is not UNSET:
            field_dict["order_line_id"] = order_line_id
        if trade_id is not UNSET:
            field_dict["trade_id"] = trade_id
        if origin is not UNSET:
            field_dict["origin"] = origin
        if follows_order is not UNSET:
            field_dict["follows_order"] = follows_order
        if expires_at is not UNSET:
            field_dict["expires_at"] = expires_at

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.object_origin import ObjectOrigin
        from ..models.quantity import Quantity

        d = dict(src_dict)
        id = d.pop("id")

        object_ = cast(Literal["stock_reservation"], d.pop("object"))
        if object_ != "stock_reservation":
            raise ValueError(
                f"object must match const 'stock_reservation', got '{object_}'"
            )

        stock_item_id = d.pop("stock_item_id")

        location_id = d.pop("location_id")

        product_id = d.pop("product_id")

        quantity = Quantity.from_dict(d.pop("quantity"))

        fulfilled = d.pop("fulfilled")

        released = d.pop("released")

        remaining = d.pop("remaining")

        status = check_stock_reservation_status(d.pop("status"))

        channel = check_stock_reservation_channel(d.pop("channel"))

        operation_id = d.pop("operation_id")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        def _parse_reference(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reference = _parse_reference(d.pop("reference", UNSET))

        def _parse_order_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        order_id = _parse_order_id(d.pop("order_id", UNSET))

        def _parse_order_line_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        order_line_id = _parse_order_line_id(d.pop("order_line_id", UNSET))

        def _parse_trade_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        trade_id = _parse_trade_id(d.pop("trade_id", UNSET))

        _origin = d.pop("origin", UNSET)
        origin: ObjectOrigin | Unset
        if isinstance(_origin, Unset):
            origin = UNSET
        else:
            origin = ObjectOrigin.from_dict(_origin)

        follows_order = d.pop("follows_order", UNSET)

        def _parse_expires_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                expires_at_type_0 = datetime.datetime.fromisoformat(data)

                return expires_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        expires_at = _parse_expires_at(d.pop("expires_at", UNSET))

        stock_reservation = cls(
            id=id,
            object_=object_,
            stock_item_id=stock_item_id,
            location_id=location_id,
            product_id=product_id,
            quantity=quantity,
            fulfilled=fulfilled,
            released=released,
            remaining=remaining,
            status=status,
            channel=channel,
            operation_id=operation_id,
            created_at=created_at,
            updated_at=updated_at,
            reference=reference,
            order_id=order_id,
            order_line_id=order_line_id,
            trade_id=trade_id,
            origin=origin,
            follows_order=follows_order,
            expires_at=expires_at,
        )

        stock_reservation.additional_properties = d
        return stock_reservation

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
