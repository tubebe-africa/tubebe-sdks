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

from ..models.batch_record_direction import (
    BatchRecordDirection,
    check_batch_record_direction,
)
from ..models.batch_record_kind import BatchRecordKind, check_batch_record_kind
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.quantity import Quantity


T = TypeVar("T", bound="BatchRecord")


@_attrs_define
class BatchRecord:
    """One of your records of a batch moving (PPB batch level). kind stock_movement: type is the movement type, direction
    from its effect on on hand. shipment_line: type shipped, at dispatch; out for the shipper, in for the consignee,
    none for the carrier. delivery_line: type received, at delivery, with the same directions. commissioning: type
    commissioned, serialised packs bound to the batch at the packaging line (a brand owner's).

    """

    id: str
    """ The record's key: the movement or commissioning ID, or the shipment or delivery ID with the line number
    (shp_…/001). """
    object_: Literal["batch_record"]
    kind: BatchRecordKind
    type_: str
    """ receipt, sale, return, adjustment, count, quarantine, release, disposal, transfer_out or transfer_in for a
    stock movement; shipped; received; commissioned. """
    direction: BatchRecordDirection
    occurred_at: datetime.datetime
    batch: str
    quantity: Quantity
    document_id: str
    """ The movement, shipment, delivery or commissioning. """
    gtin: None | str | Unset = UNSET
    product_id: None | str | Unset = UNSET
    expiry_date: datetime.date | None | Unset = UNSET
    location_id: None | str | Unset = UNSET
    """ Your location involved: the outlet, the origin you shipped from, the destination you received at, or the
    packaging site. """
    counterparty_id: None | str | Unset = UNSET
    """ The other party of a shipment or delivery: the consignee for the shipper, the shipper otherwise. """
    order_id: None | str | Unset = UNSET
    recall_id: None | str | Unset = UNSET
    """ The active recall of this batch, if any. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        object_ = self.object_

        kind: str = self.kind

        type_ = self.type_

        direction: str = self.direction

        occurred_at = self.occurred_at.isoformat()

        batch = self.batch

        quantity = self.quantity.to_dict()

        document_id = self.document_id

        gtin: None | str | Unset
        if isinstance(self.gtin, Unset):
            gtin = UNSET
        else:
            gtin = self.gtin

        product_id: None | str | Unset
        if isinstance(self.product_id, Unset):
            product_id = UNSET
        else:
            product_id = self.product_id

        expiry_date: None | str | Unset
        if isinstance(self.expiry_date, Unset):
            expiry_date = UNSET
        elif isinstance(self.expiry_date, datetime.date):
            expiry_date = self.expiry_date.isoformat()
        else:
            expiry_date = self.expiry_date

        location_id: None | str | Unset
        if isinstance(self.location_id, Unset):
            location_id = UNSET
        else:
            location_id = self.location_id

        counterparty_id: None | str | Unset
        if isinstance(self.counterparty_id, Unset):
            counterparty_id = UNSET
        else:
            counterparty_id = self.counterparty_id

        order_id: None | str | Unset
        if isinstance(self.order_id, Unset):
            order_id = UNSET
        else:
            order_id = self.order_id

        recall_id: None | str | Unset
        if isinstance(self.recall_id, Unset):
            recall_id = UNSET
        else:
            recall_id = self.recall_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "object": object_,
                "kind": kind,
                "type": type_,
                "direction": direction,
                "occurred_at": occurred_at,
                "batch": batch,
                "quantity": quantity,
                "document_id": document_id,
            }
        )
        if gtin is not UNSET:
            field_dict["gtin"] = gtin
        if product_id is not UNSET:
            field_dict["product_id"] = product_id
        if expiry_date is not UNSET:
            field_dict["expiry_date"] = expiry_date
        if location_id is not UNSET:
            field_dict["location_id"] = location_id
        if counterparty_id is not UNSET:
            field_dict["counterparty_id"] = counterparty_id
        if order_id is not UNSET:
            field_dict["order_id"] = order_id
        if recall_id is not UNSET:
            field_dict["recall_id"] = recall_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.quantity import Quantity

        d = dict(src_dict)
        id = d.pop("id")

        object_ = cast(Literal["batch_record"], d.pop("object"))
        if object_ != "batch_record":
            raise ValueError(f"object must match const 'batch_record', got '{object_}'")

        kind = check_batch_record_kind(d.pop("kind"))

        type_ = d.pop("type")

        direction = check_batch_record_direction(d.pop("direction"))

        occurred_at = datetime.datetime.fromisoformat(d.pop("occurred_at"))

        batch = d.pop("batch")

        quantity = Quantity.from_dict(d.pop("quantity"))

        document_id = d.pop("document_id")

        def _parse_gtin(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        gtin = _parse_gtin(d.pop("gtin", UNSET))

        def _parse_product_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        product_id = _parse_product_id(d.pop("product_id", UNSET))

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

        def _parse_location_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        location_id = _parse_location_id(d.pop("location_id", UNSET))

        def _parse_counterparty_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        counterparty_id = _parse_counterparty_id(d.pop("counterparty_id", UNSET))

        def _parse_order_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        order_id = _parse_order_id(d.pop("order_id", UNSET))

        def _parse_recall_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        recall_id = _parse_recall_id(d.pop("recall_id", UNSET))

        batch_record = cls(
            id=id,
            object_=object_,
            kind=kind,
            type_=type_,
            direction=direction,
            occurred_at=occurred_at,
            batch=batch,
            quantity=quantity,
            document_id=document_id,
            gtin=gtin,
            product_id=product_id,
            expiry_date=expiry_date,
            location_id=location_id,
            counterparty_id=counterparty_id,
            order_id=order_id,
            recall_id=recall_id,
        )

        batch_record.additional_properties = d
        return batch_record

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
