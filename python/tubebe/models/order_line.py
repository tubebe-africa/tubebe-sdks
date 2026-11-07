# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.order_line_acceptance_reason import (
    OrderLineAcceptanceReason,
    check_order_line_acceptance_reason,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.money import Money
    from ..models.quantity import Quantity


T = TypeVar("T", bound="OrderLine")


@_attrs_define
class OrderLine:
    line_id: str
    """ Line number or the caller's line key. """
    product_id: str
    quantity: Quantity
    offer_id: str | Unset = UNSET
    """ Offer the price was taken from. """
    unit_price: Money | Unset = UNSET
    """ A monetary amount. `amount` is a decimal string, never a float. """
    accepted_quantity: Quantity | Unset = UNSET
    acceptance_reason: OrderLineAcceptanceReason | Unset = UNSET
    """ Why the supplier accepted less than was ordered on this line, when it said. Only on a line accepted short
    (reduced or declined). """
    line_total: Money | Unset = UNSET
    """ A monetary amount. `amount` is a decimal string, never a float. """
    promised_delivery_date: datetime.date | Unset = UNSET
    """ Set by the supplier on acceptance (G22). """
    batch: str | Unset = UNSET
    """ The batch (lot) of this line, when known: requested by the buyer, or allocated by the supplier on
    acceptance. Despatch lines for it must carry this batch. """
    expiry_date: datetime.date | Unset = UNSET
    dispatched_quantity: Quantity | Unset = UNSET
    dispatched_unknown: bool | Unset = UNSET
    """ True when a shipment of this order that is not cancelled declared no despatch lines, so dispatched_quantity
    may be short of what is on the road. """
    delivered_quantity: Quantity | Unset = UNSET
    damaged_quantity: Quantity | Unset = UNSET
    cancelled_quantity: Quantity | Unset = UNSET
    outstanding_quantity: Quantity | Unset = UNSET
    invoiced_quantity: Quantity | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        line_id = self.line_id

        product_id = self.product_id

        quantity = self.quantity.to_dict()

        offer_id = self.offer_id

        unit_price: dict[str, Any] | Unset = UNSET
        if not isinstance(self.unit_price, Unset):
            unit_price = self.unit_price.to_dict()

        accepted_quantity: dict[str, Any] | Unset = UNSET
        if not isinstance(self.accepted_quantity, Unset):
            accepted_quantity = self.accepted_quantity.to_dict()

        acceptance_reason: str | Unset = UNSET
        if not isinstance(self.acceptance_reason, Unset):
            acceptance_reason = self.acceptance_reason

        line_total: dict[str, Any] | Unset = UNSET
        if not isinstance(self.line_total, Unset):
            line_total = self.line_total.to_dict()

        promised_delivery_date: str | Unset = UNSET
        if not isinstance(self.promised_delivery_date, Unset):
            promised_delivery_date = self.promised_delivery_date.isoformat()

        batch = self.batch

        expiry_date: str | Unset = UNSET
        if not isinstance(self.expiry_date, Unset):
            expiry_date = self.expiry_date.isoformat()

        dispatched_quantity: dict[str, Any] | Unset = UNSET
        if not isinstance(self.dispatched_quantity, Unset):
            dispatched_quantity = self.dispatched_quantity.to_dict()

        dispatched_unknown = self.dispatched_unknown

        delivered_quantity: dict[str, Any] | Unset = UNSET
        if not isinstance(self.delivered_quantity, Unset):
            delivered_quantity = self.delivered_quantity.to_dict()

        damaged_quantity: dict[str, Any] | Unset = UNSET
        if not isinstance(self.damaged_quantity, Unset):
            damaged_quantity = self.damaged_quantity.to_dict()

        cancelled_quantity: dict[str, Any] | Unset = UNSET
        if not isinstance(self.cancelled_quantity, Unset):
            cancelled_quantity = self.cancelled_quantity.to_dict()

        outstanding_quantity: dict[str, Any] | Unset = UNSET
        if not isinstance(self.outstanding_quantity, Unset):
            outstanding_quantity = self.outstanding_quantity.to_dict()

        invoiced_quantity: dict[str, Any] | Unset = UNSET
        if not isinstance(self.invoiced_quantity, Unset):
            invoiced_quantity = self.invoiced_quantity.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "line_id": line_id,
                "product_id": product_id,
                "quantity": quantity,
            }
        )
        if offer_id is not UNSET:
            field_dict["offer_id"] = offer_id
        if unit_price is not UNSET:
            field_dict["unit_price"] = unit_price
        if accepted_quantity is not UNSET:
            field_dict["accepted_quantity"] = accepted_quantity
        if acceptance_reason is not UNSET:
            field_dict["acceptance_reason"] = acceptance_reason
        if line_total is not UNSET:
            field_dict["line_total"] = line_total
        if promised_delivery_date is not UNSET:
            field_dict["promised_delivery_date"] = promised_delivery_date
        if batch is not UNSET:
            field_dict["batch"] = batch
        if expiry_date is not UNSET:
            field_dict["expiry_date"] = expiry_date
        if dispatched_quantity is not UNSET:
            field_dict["dispatched_quantity"] = dispatched_quantity
        if dispatched_unknown is not UNSET:
            field_dict["dispatched_unknown"] = dispatched_unknown
        if delivered_quantity is not UNSET:
            field_dict["delivered_quantity"] = delivered_quantity
        if damaged_quantity is not UNSET:
            field_dict["damaged_quantity"] = damaged_quantity
        if cancelled_quantity is not UNSET:
            field_dict["cancelled_quantity"] = cancelled_quantity
        if outstanding_quantity is not UNSET:
            field_dict["outstanding_quantity"] = outstanding_quantity
        if invoiced_quantity is not UNSET:
            field_dict["invoiced_quantity"] = invoiced_quantity

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.money import Money
        from ..models.quantity import Quantity

        d = dict(src_dict)
        line_id = d.pop("line_id")

        product_id = d.pop("product_id")

        quantity = Quantity.from_dict(d.pop("quantity"))

        offer_id = d.pop("offer_id", UNSET)

        _unit_price = d.pop("unit_price", UNSET)
        unit_price: Money | Unset
        if isinstance(_unit_price, Unset):
            unit_price = UNSET
        else:
            unit_price = Money.from_dict(_unit_price)

        _accepted_quantity = d.pop("accepted_quantity", UNSET)
        accepted_quantity: Quantity | Unset
        if isinstance(_accepted_quantity, Unset):
            accepted_quantity = UNSET
        else:
            accepted_quantity = Quantity.from_dict(_accepted_quantity)

        _acceptance_reason = d.pop("acceptance_reason", UNSET)
        acceptance_reason: OrderLineAcceptanceReason | Unset
        if isinstance(_acceptance_reason, Unset):
            acceptance_reason = UNSET
        else:
            acceptance_reason = check_order_line_acceptance_reason(_acceptance_reason)

        _line_total = d.pop("line_total", UNSET)
        line_total: Money | Unset
        if isinstance(_line_total, Unset):
            line_total = UNSET
        else:
            line_total = Money.from_dict(_line_total)

        _promised_delivery_date = d.pop("promised_delivery_date", UNSET)
        promised_delivery_date: datetime.date | Unset
        if isinstance(_promised_delivery_date, Unset):
            promised_delivery_date = UNSET
        else:
            promised_delivery_date = datetime.date.fromisoformat(
                _promised_delivery_date
            )

        batch = d.pop("batch", UNSET)

        _expiry_date = d.pop("expiry_date", UNSET)
        expiry_date: datetime.date | Unset
        if isinstance(_expiry_date, Unset):
            expiry_date = UNSET
        else:
            expiry_date = datetime.date.fromisoformat(_expiry_date)

        _dispatched_quantity = d.pop("dispatched_quantity", UNSET)
        dispatched_quantity: Quantity | Unset
        if isinstance(_dispatched_quantity, Unset):
            dispatched_quantity = UNSET
        else:
            dispatched_quantity = Quantity.from_dict(_dispatched_quantity)

        dispatched_unknown = d.pop("dispatched_unknown", UNSET)

        _delivered_quantity = d.pop("delivered_quantity", UNSET)
        delivered_quantity: Quantity | Unset
        if isinstance(_delivered_quantity, Unset):
            delivered_quantity = UNSET
        else:
            delivered_quantity = Quantity.from_dict(_delivered_quantity)

        _damaged_quantity = d.pop("damaged_quantity", UNSET)
        damaged_quantity: Quantity | Unset
        if isinstance(_damaged_quantity, Unset):
            damaged_quantity = UNSET
        else:
            damaged_quantity = Quantity.from_dict(_damaged_quantity)

        _cancelled_quantity = d.pop("cancelled_quantity", UNSET)
        cancelled_quantity: Quantity | Unset
        if isinstance(_cancelled_quantity, Unset):
            cancelled_quantity = UNSET
        else:
            cancelled_quantity = Quantity.from_dict(_cancelled_quantity)

        _outstanding_quantity = d.pop("outstanding_quantity", UNSET)
        outstanding_quantity: Quantity | Unset
        if isinstance(_outstanding_quantity, Unset):
            outstanding_quantity = UNSET
        else:
            outstanding_quantity = Quantity.from_dict(_outstanding_quantity)

        _invoiced_quantity = d.pop("invoiced_quantity", UNSET)
        invoiced_quantity: Quantity | Unset
        if isinstance(_invoiced_quantity, Unset):
            invoiced_quantity = UNSET
        else:
            invoiced_quantity = Quantity.from_dict(_invoiced_quantity)

        order_line = cls(
            line_id=line_id,
            product_id=product_id,
            quantity=quantity,
            offer_id=offer_id,
            unit_price=unit_price,
            accepted_quantity=accepted_quantity,
            acceptance_reason=acceptance_reason,
            line_total=line_total,
            promised_delivery_date=promised_delivery_date,
            batch=batch,
            expiry_date=expiry_date,
            dispatched_quantity=dispatched_quantity,
            dispatched_unknown=dispatched_unknown,
            delivered_quantity=delivered_quantity,
            damaged_quantity=damaged_quantity,
            cancelled_quantity=cancelled_quantity,
            outstanding_quantity=outstanding_quantity,
            invoiced_quantity=invoiced_quantity,
        )

        order_line.additional_properties = d
        return order_line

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
