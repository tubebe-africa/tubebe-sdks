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

from ..models.trade_channel import TradeChannel, check_trade_channel
from ..models.trade_status import TradeStatus, check_trade_status
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.counterparty_summary import CounterpartySummary
    from ..models.money import Money


T = TypeVar("T", bound="Trade")


@_attrs_define
class Trade:
    """One qualifying trade (DS-156): established when an order is accepted; completed when it is fulfilled, when its
    remainder is closed, or when it is cancelled after goods were delivered (delivered goods stay a trade, at their
    delivered value); cancelled with an order that delivered nothing. Every document of the trade links to it while
    keeping its own ID. Visible to the buyer and the supplier; the linked IDs are those the caller can see.

    """

    id: str
    object_: Literal["trade"]
    status: TradeStatus
    channel: TradeChannel
    buyer_id: str
    supplier_id: str
    order_id: str
    shipment_ids: list[str]
    delivery_ids: list[str]
    invoice_ids: list[str]
    credit_note_ids: list[str]
    established_at: datetime.datetime
    order_number: None | str | Unset = UNSET
    """ The buyer's PO number of the trade's order (Order.number); null when the buyer gave none. """
    buyer: CounterpartySummary | Unset = UNSET
    """ A party to an order, shipment or invoice, as a list row shows it (DS-231 (1)): only fields of the directory
    profile that GET /organizations/{organization_id} returns for a counterparty, so it never shows more than that
    profile (no tax PIN, registration number, GLN, address or contact). The names are withheld from AI agent
    credentials (agent projection; a sole trader's name is personal data, DS-207). Your own organisation appears the
    same way. """
    supplier: CounterpartySummary | Unset = UNSET
    """ A party to an order, shipment or invoice, as a list row shows it (DS-231 (1)): only fields of the directory
    profile that GET /organizations/{organization_id} returns for a counterparty, so it never shows more than that
    profile (no tax PIN, registration number, GLN, address or contact). The names are withheld from AI agent
    credentials (agent projection; a sole trader's name is personal data, DS-207). Your own organisation appears the
    same way. """
    value: Money | None | Unset = UNSET
    """ Accepted goods value excluding tax; null while an accepted line is unpriced. Never restated. """
    delivered_value: Money | None | Unset = UNSET
    """ Delivered goods value excluding tax: delivered quantity × unit price per line, rounded per line (CI-34).
    Live while the trade is open, fixed when it ends (once): the value GTV recognises (DS-146). Null while a line
    with delivered goods is unpriced. """
    completed_at: datetime.datetime | None | Unset = UNSET
    cancelled_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.money import Money

        id = self.id

        object_ = self.object_

        status: str = self.status

        channel: str = self.channel

        buyer_id = self.buyer_id

        supplier_id = self.supplier_id

        order_id = self.order_id

        shipment_ids = self.shipment_ids

        delivery_ids = self.delivery_ids

        invoice_ids = self.invoice_ids

        credit_note_ids = self.credit_note_ids

        established_at = self.established_at.isoformat()

        order_number: None | str | Unset
        if isinstance(self.order_number, Unset):
            order_number = UNSET
        else:
            order_number = self.order_number

        buyer: dict[str, Any] | Unset = UNSET
        if not isinstance(self.buyer, Unset):
            buyer = self.buyer.to_dict()

        supplier: dict[str, Any] | Unset = UNSET
        if not isinstance(self.supplier, Unset):
            supplier = self.supplier.to_dict()

        value: dict[str, Any] | None | Unset
        if isinstance(self.value, Unset):
            value = UNSET
        elif isinstance(self.value, Money):
            value = self.value.to_dict()
        else:
            value = self.value

        delivered_value: dict[str, Any] | None | Unset
        if isinstance(self.delivered_value, Unset):
            delivered_value = UNSET
        elif isinstance(self.delivered_value, Money):
            delivered_value = self.delivered_value.to_dict()
        else:
            delivered_value = self.delivered_value

        completed_at: None | str | Unset
        if isinstance(self.completed_at, Unset):
            completed_at = UNSET
        elif isinstance(self.completed_at, datetime.datetime):
            completed_at = self.completed_at.isoformat()
        else:
            completed_at = self.completed_at

        cancelled_at: None | str | Unset
        if isinstance(self.cancelled_at, Unset):
            cancelled_at = UNSET
        elif isinstance(self.cancelled_at, datetime.datetime):
            cancelled_at = self.cancelled_at.isoformat()
        else:
            cancelled_at = self.cancelled_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "object": object_,
                "status": status,
                "channel": channel,
                "buyer_id": buyer_id,
                "supplier_id": supplier_id,
                "order_id": order_id,
                "shipment_ids": shipment_ids,
                "delivery_ids": delivery_ids,
                "invoice_ids": invoice_ids,
                "credit_note_ids": credit_note_ids,
                "established_at": established_at,
            }
        )
        if order_number is not UNSET:
            field_dict["order_number"] = order_number
        if buyer is not UNSET:
            field_dict["buyer"] = buyer
        if supplier is not UNSET:
            field_dict["supplier"] = supplier
        if value is not UNSET:
            field_dict["value"] = value
        if delivered_value is not UNSET:
            field_dict["delivered_value"] = delivered_value
        if completed_at is not UNSET:
            field_dict["completed_at"] = completed_at
        if cancelled_at is not UNSET:
            field_dict["cancelled_at"] = cancelled_at

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.counterparty_summary import CounterpartySummary
        from ..models.money import Money

        d = dict(src_dict)
        id = d.pop("id")

        object_ = cast(Literal["trade"], d.pop("object"))
        if object_ != "trade":
            raise ValueError(f"object must match const 'trade', got '{object_}'")

        status = check_trade_status(d.pop("status"))

        channel = check_trade_channel(d.pop("channel"))

        buyer_id = d.pop("buyer_id")

        supplier_id = d.pop("supplier_id")

        order_id = d.pop("order_id")

        shipment_ids = cast(list[str], d.pop("shipment_ids"))

        delivery_ids = cast(list[str], d.pop("delivery_ids"))

        invoice_ids = cast(list[str], d.pop("invoice_ids"))

        credit_note_ids = cast(list[str], d.pop("credit_note_ids"))

        established_at = datetime.datetime.fromisoformat(d.pop("established_at"))

        def _parse_order_number(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        order_number = _parse_order_number(d.pop("order_number", UNSET))

        _buyer = d.pop("buyer", UNSET)
        buyer: CounterpartySummary | Unset
        if isinstance(_buyer, Unset):
            buyer = UNSET
        else:
            buyer = CounterpartySummary.from_dict(_buyer)

        _supplier = d.pop("supplier", UNSET)
        supplier: CounterpartySummary | Unset
        if isinstance(_supplier, Unset):
            supplier = UNSET
        else:
            supplier = CounterpartySummary.from_dict(_supplier)

        def _parse_value(data: object) -> Money | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                value_type_0 = Money.from_dict(data)

                return value_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Money | None | Unset, data)

        value = _parse_value(d.pop("value", UNSET))

        def _parse_delivered_value(data: object) -> Money | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                delivered_value_type_0 = Money.from_dict(data)

                return delivered_value_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Money | None | Unset, data)

        delivered_value = _parse_delivered_value(d.pop("delivered_value", UNSET))

        def _parse_completed_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                completed_at_type_0 = datetime.datetime.fromisoformat(data)

                return completed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        completed_at = _parse_completed_at(d.pop("completed_at", UNSET))

        def _parse_cancelled_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                cancelled_at_type_0 = datetime.datetime.fromisoformat(data)

                return cancelled_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        cancelled_at = _parse_cancelled_at(d.pop("cancelled_at", UNSET))

        trade = cls(
            id=id,
            object_=object_,
            status=status,
            channel=channel,
            buyer_id=buyer_id,
            supplier_id=supplier_id,
            order_id=order_id,
            shipment_ids=shipment_ids,
            delivery_ids=delivery_ids,
            invoice_ids=invoice_ids,
            credit_note_ids=credit_note_ids,
            established_at=established_at,
            order_number=order_number,
            buyer=buyer,
            supplier=supplier,
            value=value,
            delivered_value=delivered_value,
            completed_at=completed_at,
            cancelled_at=cancelled_at,
        )

        trade.additional_properties = d
        return trade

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
