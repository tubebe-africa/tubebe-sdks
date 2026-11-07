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

from ..models.delivery_failure_reason import (
    DeliveryFailureReason,
    check_delivery_failure_reason,
)
from ..models.delivery_status import DeliveryStatus, check_delivery_status
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.delivery_lines_item import DeliveryLinesItem
    from ..models.order_reference import OrderReference
    from ..models.proof_of_delivery import ProofOfDelivery


T = TypeVar("T", bound="Delivery")


@_attrs_define
class Delivery:
    """Handover of a shipment at its destination (ePOD). Completing a delivery marks the shipment delivered."""

    id: str
    object_: Literal["delivery"]
    shipment_id: str
    status: DeliveryStatus
    created_at: datetime.datetime
    orders: list[OrderReference] | Unset = UNSET
    """ The orders of the delivered shipment, with the buyer's PO numbers, as Shipment.orders. In API responses and
    in every delivery.* event (CI-03). """
    trade_ids: list[str] | Unset = UNSET
    """ The trades delivered (DS-156). """
    delivered_at: datetime.datetime | Unset = UNSET
    lines: list[DeliveryLinesItem] | Unset = UNSET
    """ Received quantity per order line (and per batch, for a batch-tracked line); omit when everything was
    received in full (what the shipment's despatch lines carried, when it declared them). """
    proof: ProofOfDelivery | Unset = UNSET
    """ Evidence captured at handover. At least one proof method is required; the consignee's delivery code (otp) is
    the strongest and the preferred one (DS-021). """
    failure_reason: DeliveryFailureReason | Unset = UNSET
    notes: str | Unset = UNSET
    receiver_location_id: str | Unset = UNSET
    """ Where the goods were received, when not at the shipment's destination: one of the consignee's locations. The
    geofence is checked against it (G23). """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        object_ = self.object_

        shipment_id = self.shipment_id

        status: str = self.status

        created_at = self.created_at.isoformat()

        orders: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.orders, Unset):
            orders = []
            for orders_item_data in self.orders:
                orders_item = orders_item_data.to_dict()
                orders.append(orders_item)

        trade_ids: list[str] | Unset = UNSET
        if not isinstance(self.trade_ids, Unset):
            trade_ids = self.trade_ids

        delivered_at: str | Unset = UNSET
        if not isinstance(self.delivered_at, Unset):
            delivered_at = self.delivered_at.isoformat()

        lines: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.lines, Unset):
            lines = []
            for lines_item_data in self.lines:
                lines_item = lines_item_data.to_dict()
                lines.append(lines_item)

        proof: dict[str, Any] | Unset = UNSET
        if not isinstance(self.proof, Unset):
            proof = self.proof.to_dict()

        failure_reason: str | Unset = UNSET
        if not isinstance(self.failure_reason, Unset):
            failure_reason = self.failure_reason

        notes = self.notes

        receiver_location_id = self.receiver_location_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "object": object_,
                "shipment_id": shipment_id,
                "status": status,
                "created_at": created_at,
            }
        )
        if orders is not UNSET:
            field_dict["orders"] = orders
        if trade_ids is not UNSET:
            field_dict["trade_ids"] = trade_ids
        if delivered_at is not UNSET:
            field_dict["delivered_at"] = delivered_at
        if lines is not UNSET:
            field_dict["lines"] = lines
        if proof is not UNSET:
            field_dict["proof"] = proof
        if failure_reason is not UNSET:
            field_dict["failure_reason"] = failure_reason
        if notes is not UNSET:
            field_dict["notes"] = notes
        if receiver_location_id is not UNSET:
            field_dict["receiver_location_id"] = receiver_location_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.delivery_lines_item import DeliveryLinesItem
        from ..models.order_reference import OrderReference
        from ..models.proof_of_delivery import ProofOfDelivery

        d = dict(src_dict)
        id = d.pop("id")

        object_ = cast(Literal["delivery"], d.pop("object"))
        if object_ != "delivery":
            raise ValueError(f"object must match const 'delivery', got '{object_}'")

        shipment_id = d.pop("shipment_id")

        status = check_delivery_status(d.pop("status"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        _orders = d.pop("orders", UNSET)
        orders: list[OrderReference] | Unset = UNSET
        if _orders is not UNSET:
            orders = []
            for orders_item_data in _orders:
                orders_item = OrderReference.from_dict(orders_item_data)

                orders.append(orders_item)

        trade_ids = cast(list[str], d.pop("trade_ids", UNSET))

        _delivered_at = d.pop("delivered_at", UNSET)
        delivered_at: datetime.datetime | Unset
        if isinstance(_delivered_at, Unset):
            delivered_at = UNSET
        else:
            delivered_at = datetime.datetime.fromisoformat(_delivered_at)

        _lines = d.pop("lines", UNSET)
        lines: list[DeliveryLinesItem] | Unset = UNSET
        if _lines is not UNSET:
            lines = []
            for lines_item_data in _lines:
                lines_item = DeliveryLinesItem.from_dict(lines_item_data)

                lines.append(lines_item)

        _proof = d.pop("proof", UNSET)
        proof: ProofOfDelivery | Unset
        if isinstance(_proof, Unset):
            proof = UNSET
        else:
            proof = ProofOfDelivery.from_dict(_proof)

        _failure_reason = d.pop("failure_reason", UNSET)
        failure_reason: DeliveryFailureReason | Unset
        if isinstance(_failure_reason, Unset):
            failure_reason = UNSET
        else:
            failure_reason = check_delivery_failure_reason(_failure_reason)

        notes = d.pop("notes", UNSET)

        receiver_location_id = d.pop("receiver_location_id", UNSET)

        delivery = cls(
            id=id,
            object_=object_,
            shipment_id=shipment_id,
            status=status,
            created_at=created_at,
            orders=orders,
            trade_ids=trade_ids,
            delivered_at=delivered_at,
            lines=lines,
            proof=proof,
            failure_reason=failure_reason,
            notes=notes,
            receiver_location_id=receiver_location_id,
        )

        delivery.additional_properties = d
        return delivery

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
