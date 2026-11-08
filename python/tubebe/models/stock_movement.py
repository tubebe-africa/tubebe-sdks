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

from ..models.stock_movement_reason_type_1 import (
    StockMovementReasonType1,
    check_stock_movement_reason_type_1,
)
from ..models.stock_movement_reason_type_2_type_1 import (
    StockMovementReasonType2Type1,
    check_stock_movement_reason_type_2_type_1,
)
from ..models.stock_movement_reason_type_3_type_1 import (
    StockMovementReasonType3Type1,
    check_stock_movement_reason_type_3_type_1,
)
from ..models.stock_movement_source import (
    StockMovementSource,
    check_stock_movement_source,
)
from ..models.stock_movement_type import StockMovementType, check_stock_movement_type
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.object_origin import ObjectOrigin
    from ..models.quantity import Quantity
    from ..models.source_values import SourceValues


T = TypeVar("T", bound="StockMovement")


@_attrs_define
class StockMovement:
    """One committed stock operation (append-only). Effects on on_hand: receipt +, sale −, return +, adjustment ± (signed
    quantity via `direction`), count sets the balance as of `occurred_at`, quarantine and release move stock between
    available and quarantined (on_hand unchanged), disposal removes quarantined stock.

    """

    id: str
    object_: Literal["stock_movement"]
    stock_item_id: str
    location_id: str
    product_id: str
    type_: StockMovementType
    """ transfer_out and transfer_in are recorded only through POST /inventory/transfers. """
    quantity: Quantity
    on_hand_change: str
    on_hand_after: str
    operation_id: str
    """ The client's unique ID for this operation (offline queue). Resending it never records twice. """
    source: StockMovementSource
    occurred_at: datetime.datetime
    """ When it happened (device clock). """
    created_at: datetime.datetime
    """ When the ledger recorded it. """
    reason: (
        None
        | StockMovementReasonType1
        | StockMovementReasonType2Type1
        | StockMovementReasonType3Type1
        | Unset
    ) = UNSET
    device_id: None | str | Unset = UNSET
    reference: None | str | Unset = UNSET
    """ The document behind it, such as a receipt, sale or order number. """
    note: None | str | Unset = UNSET
    exception_id: None | str | Unset = UNSET
    """ Set when this movement raised an inventory exception. """
    order_id: None | str | Unset = UNSET
    """ The purchase order a receipt arrived on (it settles that order's incoming stock). """
    trade_id: None | str | Unset = UNSET
    reservation_id: None | str | Unset = UNSET
    """ The reservation this sale fulfilled. """
    transfer_id: None | str | Unset = UNSET
    """ The transfer this movement is one side of. """
    batch: None | str | Unset = UNSET
    """ The batch (lot) moved (PPB batch level). """
    expiry_date: datetime.date | None | Unset = UNSET
    origin: ObjectOrigin | Unset = UNSET
    """ Which of your connections created this object: set when the write sent the `Tubebe-Connection` header. Shown
    to the connection's own organisation only (never to a counterparty); absent otherwise. """
    source_values: SourceValues | Unset = UNSET
    """ What the source system itself said about this object, kept verbatim beside Tubebe's canonical fields (which
    stay authoritative): its own status and its description, its codes, and the local time it gave. Recorded with
    the connection that relayed it and when Tubebe received it. Shown to the connection's own organisation only
    (never to a counterparty); absent otherwise. Shown while connector_kit_enabled is on for your organisation. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        object_ = self.object_

        stock_item_id = self.stock_item_id

        location_id = self.location_id

        product_id = self.product_id

        type_: str = self.type_

        quantity = self.quantity.to_dict()

        on_hand_change = self.on_hand_change

        on_hand_after = self.on_hand_after

        operation_id = self.operation_id

        source: str = self.source

        occurred_at = self.occurred_at.isoformat()

        created_at = self.created_at.isoformat()

        reason: None | str | Unset
        if isinstance(self.reason, Unset):
            reason = UNSET
        elif (
            isinstance(self.reason, str)
            or isinstance(self.reason, str)
            or isinstance(self.reason, str)
        ):
            reason = self.reason
        else:
            reason = self.reason

        device_id: None | str | Unset
        if isinstance(self.device_id, Unset):
            device_id = UNSET
        else:
            device_id = self.device_id

        reference: None | str | Unset
        if isinstance(self.reference, Unset):
            reference = UNSET
        else:
            reference = self.reference

        note: None | str | Unset
        if isinstance(self.note, Unset):
            note = UNSET
        else:
            note = self.note

        exception_id: None | str | Unset
        if isinstance(self.exception_id, Unset):
            exception_id = UNSET
        else:
            exception_id = self.exception_id

        order_id: None | str | Unset
        if isinstance(self.order_id, Unset):
            order_id = UNSET
        else:
            order_id = self.order_id

        trade_id: None | str | Unset
        if isinstance(self.trade_id, Unset):
            trade_id = UNSET
        else:
            trade_id = self.trade_id

        reservation_id: None | str | Unset
        if isinstance(self.reservation_id, Unset):
            reservation_id = UNSET
        else:
            reservation_id = self.reservation_id

        transfer_id: None | str | Unset
        if isinstance(self.transfer_id, Unset):
            transfer_id = UNSET
        else:
            transfer_id = self.transfer_id

        batch: None | str | Unset
        if isinstance(self.batch, Unset):
            batch = UNSET
        else:
            batch = self.batch

        expiry_date: None | str | Unset
        if isinstance(self.expiry_date, Unset):
            expiry_date = UNSET
        elif isinstance(self.expiry_date, datetime.date):
            expiry_date = self.expiry_date.isoformat()
        else:
            expiry_date = self.expiry_date

        origin: dict[str, Any] | Unset = UNSET
        if not isinstance(self.origin, Unset):
            origin = self.origin.to_dict()

        source_values: dict[str, Any] | Unset = UNSET
        if not isinstance(self.source_values, Unset):
            source_values = self.source_values.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "object": object_,
                "stock_item_id": stock_item_id,
                "location_id": location_id,
                "product_id": product_id,
                "type": type_,
                "quantity": quantity,
                "on_hand_change": on_hand_change,
                "on_hand_after": on_hand_after,
                "operation_id": operation_id,
                "source": source,
                "occurred_at": occurred_at,
                "created_at": created_at,
            }
        )
        if reason is not UNSET:
            field_dict["reason"] = reason
        if device_id is not UNSET:
            field_dict["device_id"] = device_id
        if reference is not UNSET:
            field_dict["reference"] = reference
        if note is not UNSET:
            field_dict["note"] = note
        if exception_id is not UNSET:
            field_dict["exception_id"] = exception_id
        if order_id is not UNSET:
            field_dict["order_id"] = order_id
        if trade_id is not UNSET:
            field_dict["trade_id"] = trade_id
        if reservation_id is not UNSET:
            field_dict["reservation_id"] = reservation_id
        if transfer_id is not UNSET:
            field_dict["transfer_id"] = transfer_id
        if batch is not UNSET:
            field_dict["batch"] = batch
        if expiry_date is not UNSET:
            field_dict["expiry_date"] = expiry_date
        if origin is not UNSET:
            field_dict["origin"] = origin
        if source_values is not UNSET:
            field_dict["source_values"] = source_values

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.object_origin import ObjectOrigin
        from ..models.quantity import Quantity
        from ..models.source_values import SourceValues

        d = dict(src_dict)
        id = d.pop("id")

        object_ = cast(Literal["stock_movement"], d.pop("object"))
        if object_ != "stock_movement":
            raise ValueError(
                f"object must match const 'stock_movement', got '{object_}'"
            )

        stock_item_id = d.pop("stock_item_id")

        location_id = d.pop("location_id")

        product_id = d.pop("product_id")

        type_ = check_stock_movement_type(d.pop("type"))

        quantity = Quantity.from_dict(d.pop("quantity"))

        on_hand_change = d.pop("on_hand_change")

        on_hand_after = d.pop("on_hand_after")

        operation_id = d.pop("operation_id")

        source = check_stock_movement_source(d.pop("source"))

        occurred_at = datetime.datetime.fromisoformat(d.pop("occurred_at"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        def _parse_reason(
            data: object,
        ) -> (
            None
            | StockMovementReasonType1
            | StockMovementReasonType2Type1
            | StockMovementReasonType3Type1
            | Unset
        ):
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                reason_type_1 = check_stock_movement_reason_type_1(data)

                return reason_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                reason_type_2_type_1 = check_stock_movement_reason_type_2_type_1(data)

                return reason_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                reason_type_3_type_1 = check_stock_movement_reason_type_3_type_1(data)

                return reason_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                None
                | StockMovementReasonType1
                | StockMovementReasonType2Type1
                | StockMovementReasonType3Type1
                | Unset,
                data,
            )

        reason = _parse_reason(d.pop("reason", UNSET))

        def _parse_device_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        device_id = _parse_device_id(d.pop("device_id", UNSET))

        def _parse_reference(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reference = _parse_reference(d.pop("reference", UNSET))

        def _parse_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        note = _parse_note(d.pop("note", UNSET))

        def _parse_exception_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        exception_id = _parse_exception_id(d.pop("exception_id", UNSET))

        def _parse_order_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        order_id = _parse_order_id(d.pop("order_id", UNSET))

        def _parse_trade_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        trade_id = _parse_trade_id(d.pop("trade_id", UNSET))

        def _parse_reservation_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reservation_id = _parse_reservation_id(d.pop("reservation_id", UNSET))

        def _parse_transfer_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        transfer_id = _parse_transfer_id(d.pop("transfer_id", UNSET))

        def _parse_batch(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        batch = _parse_batch(d.pop("batch", UNSET))

        def _parse_expiry_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                expiry_date_type_0 = datetime.date.fromisoformat(data)

                return expiry_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        expiry_date = _parse_expiry_date(d.pop("expiry_date", UNSET))

        _origin = d.pop("origin", UNSET)
        origin: ObjectOrigin | Unset
        if isinstance(_origin, Unset):
            origin = UNSET
        else:
            origin = ObjectOrigin.from_dict(_origin)

        _source_values = d.pop("source_values", UNSET)
        source_values: SourceValues | Unset
        if isinstance(_source_values, Unset):
            source_values = UNSET
        else:
            source_values = SourceValues.from_dict(_source_values)

        stock_movement = cls(
            id=id,
            object_=object_,
            stock_item_id=stock_item_id,
            location_id=location_id,
            product_id=product_id,
            type_=type_,
            quantity=quantity,
            on_hand_change=on_hand_change,
            on_hand_after=on_hand_after,
            operation_id=operation_id,
            source=source,
            occurred_at=occurred_at,
            created_at=created_at,
            reason=reason,
            device_id=device_id,
            reference=reference,
            note=note,
            exception_id=exception_id,
            order_id=order_id,
            trade_id=trade_id,
            reservation_id=reservation_id,
            transfer_id=transfer_id,
            batch=batch,
            expiry_date=expiry_date,
            origin=origin,
            source_values=source_values,
        )

        stock_movement.additional_properties = d
        return stock_movement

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
