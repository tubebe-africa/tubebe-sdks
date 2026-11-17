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

from ..models.order_cancelled_by import OrderCancelledBy, check_order_cancelled_by
from ..models.order_channel import OrderChannel, check_order_channel
from ..models.order_invoice_basis import OrderInvoiceBasis, check_order_invoice_basis
from ..models.order_status import OrderStatus, check_order_status
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.counterparty_summary import CounterpartySummary
    from ..models.custom_fields import CustomFields
    from ..models.incoterm import Incoterm
    from ..models.metadata import Metadata
    from ..models.money import Money
    from ..models.object_origin import ObjectOrigin
    from ..models.order_auto_acceptance import OrderAutoAcceptance
    from ..models.order_line import OrderLine
    from ..models.order_promise_revision import OrderPromiseRevision
    from ..models.order_remainder_closure import OrderRemainderClosure
    from ..models.payment_terms import PaymentTerms
    from ..models.source_values import SourceValues


T = TypeVar("T", bound="Order")


@_attrs_define
class Order:
    """A purchase order from buyer to supplier. The supplier's acceptance is the order response. Conversational drafts
    (WhatsApp, AI assistance) are held outside the Order object; an Order exists only once the buyer confirms.

    """

    id: str
    object_: Literal["order"]
    buyer_id: str
    supplier_id: str
    status: OrderStatus
    """ submitted → accepted | rejected; accepted → partially_fulfilled → fulfilled. closed (added 2026-10-25;
    "Closed short" in the Workspace): the remainder of a partly delivered order was closed (close-remainder), so it
    ended with part delivered; its lines show the delivered and cancelled quantities. Cancellable until fulfilled,
    never while a shipment of it is open (409 shipment_in_flight); a partly delivered order is closed, not cancelled
    (cancelling one is deprecated: 409 use_close_remainder from 2027-10-25). Clients must tolerate new values. """
    lines: list[OrderLine]
    currency: str
    created_at: datetime.datetime
    number: str | Unset = UNSET
    """ Buyer's PO number. """
    buyer: CounterpartySummary | Unset = UNSET
    """ A party to an order, shipment or invoice, as a list row shows it: only fields of the directory profile that
    GET /organizations/{organization_id} returns for a counterparty, so it never shows more than that profile (no
    tax PIN, registration number, GLN, address or contact). The names are withheld from AI agent credentials (agent
    projection; a sole trader's name is personal data). Your own organisation appears the same way. """
    supplier: CounterpartySummary | Unset = UNSET
    """ A party to an order, shipment or invoice, as a list row shows it: only fields of the directory profile that
    GET /organizations/{organization_id} returns for a counterparty, so it never shows more than that profile (no
    tax PIN, registration number, GLN, address or contact). The names are withheld from AI agent credentials (agent
    projection; a sole trader's name is personal data). Your own organisation appears the same way. """
    ship_to_location_id: str | Unset = UNSET
    requested_delivery_date: datetime.date | Unset = UNSET
    promised_delivery_date: datetime.date | Unset = UNSET
    """ The supplier's promise, set on acceptance (UBL PromisedDeliveryPeriod). """
    trade_id: None | str | Unset = UNSET
    """ The canonical trade ID, assigned when the supplier accepts the order. """
    total: Money | Unset = UNSET
    """ A monetary amount. `amount` is a decimal string, never a float. """
    channel: OrderChannel | Unset = UNSET
    """ Where the order was placed. Derived from the caller, never from the request body: an order placed from a
    messaging channel (whatsapp, telegram) is placed as the linked person and carries that channel. """
    rejection_reason: str | Unset = UNSET
    acceptance_note: str | Unset = UNSET
    """ The supplier's note to the buyer, given on acceptance (for example what was left out and when it is back in
    stock). Both parties see it; order.accepted carries it. """
    cancellation_reason: str | Unset = UNSET
    """ Why the order was cancelled. """
    cancelled_by: OrderCancelledBy | Unset = UNSET
    """ Which party cancelled the order: a party role, never a person. Present once the order is cancelled;
    order.cancelled events logged before it was added (2026-10-21) do not carry it. """
    trading_terms_id: None | str | Unset = UNSET
    """ The supplier's trading terms for this buyer in force when the order was placed; null when there were none.
    """
    payment_terms: PaymentTerms | Unset = UNSET
    """ Payment terms (UBL PaymentTerms BT-20). net_days sets due_date from the issue date when due_date is not
    given. """
    auto_acceptance: OrderAutoAcceptance | Unset = UNSET
    """ Present when the supplier's trading terms accept orders automatically. pending: the Order Orchestrator will
    accept the order in full on the supplier's behalf within seconds (order.accepted). accepted: it did. held: the
    order was left for the supplier to answer; reasons say why and are shown to the supplier only. """
    invoice_basis: OrderInvoiceBasis | Unset = UNSET
    """ What the supplier may invoice per line: delivered (the delivered quantity), or accepted (the accepted
    quantity, less what was closed) when the order was placed under trading terms that invoice on acceptance and
    that the buyer agreed to. """
    remainder_closure: OrderRemainderClosure | Unset = UNSET
    """ Who closed the order's remainder, when and why (POST /orders/{id}/close-remainder). """
    incoterm: Incoterm | Unset = UNSET
    """ An Incoterms® 2020 rule with its named place (international_trade_terms_enabled; off, a request that carries
    one is refused with 422 unknown_field). Information on the trade: Tubebe never changes a custodian, an owner, a
    price or a payment because of it. On a consignment the trace shows where risk passes under it (risk_transfer).
    """
    exchange_rate: str | Unset = UNSET
    """ On an order in a currency other than KES, the rate the buyer stated, as KES per one unit of currency, with
    exchange_rate_date. Shown with the order; no amount is ever converted with it. Absent when none. """
    exchange_rate_date: datetime.date | Unset = UNSET
    """ The date of exchange_rate. """
    promise_history: list[OrderPromiseRevision] | Unset = UNSET
    """ Every revision of the promised delivery dates after acceptance, oldest first. """
    custom_fields: CustomFields | Unset = UNSET
    """ Namespaced custom fields (`<namespace>.<field>`), typed and validated against the organisation's
    definitions. """
    metadata: Metadata | Unset = UNSET
    """ Up to 50 caller-defined string pairs for your own references. Never interpreted by Tubebe. """
    origin: ObjectOrigin | Unset = UNSET
    """ Which of your connections created this object: set when the write sent the `Tubebe-Connection` header. Shown
    to the connection's own organisation only (never to a counterparty); absent otherwise. """
    source_values: SourceValues | Unset = UNSET
    """ What the source system itself said about this object, kept verbatim beside Tubebe's canonical fields (which
    stay authoritative): its own status and its description, its codes, and the local time it gave. Recorded with
    the connection that relayed it and when Tubebe received it. Shown to the connection's own organisation only
    (never to a counterparty); absent otherwise. Shown while connector_kit_enabled is on for your organisation. """
    updated_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        object_ = self.object_

        buyer_id = self.buyer_id

        supplier_id = self.supplier_id

        status: str = self.status

        lines = []
        for lines_item_data in self.lines:
            lines_item = lines_item_data.to_dict()
            lines.append(lines_item)

        currency = self.currency

        created_at = self.created_at.isoformat()

        number = self.number

        buyer: dict[str, Any] | Unset = UNSET
        if not isinstance(self.buyer, Unset):
            buyer = self.buyer.to_dict()

        supplier: dict[str, Any] | Unset = UNSET
        if not isinstance(self.supplier, Unset):
            supplier = self.supplier.to_dict()

        ship_to_location_id = self.ship_to_location_id

        requested_delivery_date: str | Unset = UNSET
        if not isinstance(self.requested_delivery_date, Unset):
            requested_delivery_date = self.requested_delivery_date.isoformat()

        promised_delivery_date: str | Unset = UNSET
        if not isinstance(self.promised_delivery_date, Unset):
            promised_delivery_date = self.promised_delivery_date.isoformat()

        trade_id: None | str | Unset
        if isinstance(self.trade_id, Unset):
            trade_id = UNSET
        else:
            trade_id = self.trade_id

        total: dict[str, Any] | Unset = UNSET
        if not isinstance(self.total, Unset):
            total = self.total.to_dict()

        channel: str | Unset = UNSET
        if not isinstance(self.channel, Unset):
            channel = self.channel

        rejection_reason = self.rejection_reason

        acceptance_note = self.acceptance_note

        cancellation_reason = self.cancellation_reason

        cancelled_by: str | Unset = UNSET
        if not isinstance(self.cancelled_by, Unset):
            cancelled_by = self.cancelled_by

        trading_terms_id: None | str | Unset
        if isinstance(self.trading_terms_id, Unset):
            trading_terms_id = UNSET
        else:
            trading_terms_id = self.trading_terms_id

        payment_terms: dict[str, Any] | Unset = UNSET
        if not isinstance(self.payment_terms, Unset):
            payment_terms = self.payment_terms.to_dict()

        auto_acceptance: dict[str, Any] | Unset = UNSET
        if not isinstance(self.auto_acceptance, Unset):
            auto_acceptance = self.auto_acceptance.to_dict()

        invoice_basis: str | Unset = UNSET
        if not isinstance(self.invoice_basis, Unset):
            invoice_basis = self.invoice_basis

        remainder_closure: dict[str, Any] | Unset = UNSET
        if not isinstance(self.remainder_closure, Unset):
            remainder_closure = self.remainder_closure.to_dict()

        incoterm: dict[str, Any] | Unset = UNSET
        if not isinstance(self.incoterm, Unset):
            incoterm = self.incoterm.to_dict()

        exchange_rate = self.exchange_rate

        exchange_rate_date: str | Unset = UNSET
        if not isinstance(self.exchange_rate_date, Unset):
            exchange_rate_date = self.exchange_rate_date.isoformat()

        promise_history: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.promise_history, Unset):
            promise_history = []
            for promise_history_item_data in self.promise_history:
                promise_history_item = promise_history_item_data.to_dict()
                promise_history.append(promise_history_item)

        custom_fields: dict[str, Any] | Unset = UNSET
        if not isinstance(self.custom_fields, Unset):
            custom_fields = self.custom_fields.to_dict()

        metadata: dict[str, Any] | Unset = UNSET
        if not isinstance(self.metadata, Unset):
            metadata = self.metadata.to_dict()

        origin: dict[str, Any] | Unset = UNSET
        if not isinstance(self.origin, Unset):
            origin = self.origin.to_dict()

        source_values: dict[str, Any] | Unset = UNSET
        if not isinstance(self.source_values, Unset):
            source_values = self.source_values.to_dict()

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "object": object_,
                "buyer_id": buyer_id,
                "supplier_id": supplier_id,
                "status": status,
                "lines": lines,
                "currency": currency,
                "created_at": created_at,
            }
        )
        if number is not UNSET:
            field_dict["number"] = number
        if buyer is not UNSET:
            field_dict["buyer"] = buyer
        if supplier is not UNSET:
            field_dict["supplier"] = supplier
        if ship_to_location_id is not UNSET:
            field_dict["ship_to_location_id"] = ship_to_location_id
        if requested_delivery_date is not UNSET:
            field_dict["requested_delivery_date"] = requested_delivery_date
        if promised_delivery_date is not UNSET:
            field_dict["promised_delivery_date"] = promised_delivery_date
        if trade_id is not UNSET:
            field_dict["trade_id"] = trade_id
        if total is not UNSET:
            field_dict["total"] = total
        if channel is not UNSET:
            field_dict["channel"] = channel
        if rejection_reason is not UNSET:
            field_dict["rejection_reason"] = rejection_reason
        if acceptance_note is not UNSET:
            field_dict["acceptance_note"] = acceptance_note
        if cancellation_reason is not UNSET:
            field_dict["cancellation_reason"] = cancellation_reason
        if cancelled_by is not UNSET:
            field_dict["cancelled_by"] = cancelled_by
        if trading_terms_id is not UNSET:
            field_dict["trading_terms_id"] = trading_terms_id
        if payment_terms is not UNSET:
            field_dict["payment_terms"] = payment_terms
        if auto_acceptance is not UNSET:
            field_dict["auto_acceptance"] = auto_acceptance
        if invoice_basis is not UNSET:
            field_dict["invoice_basis"] = invoice_basis
        if remainder_closure is not UNSET:
            field_dict["remainder_closure"] = remainder_closure
        if incoterm is not UNSET:
            field_dict["incoterm"] = incoterm
        if exchange_rate is not UNSET:
            field_dict["exchange_rate"] = exchange_rate
        if exchange_rate_date is not UNSET:
            field_dict["exchange_rate_date"] = exchange_rate_date
        if promise_history is not UNSET:
            field_dict["promise_history"] = promise_history
        if custom_fields is not UNSET:
            field_dict["custom_fields"] = custom_fields
        if metadata is not UNSET:
            field_dict["metadata"] = metadata
        if origin is not UNSET:
            field_dict["origin"] = origin
        if source_values is not UNSET:
            field_dict["source_values"] = source_values
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.counterparty_summary import CounterpartySummary
        from ..models.custom_fields import CustomFields
        from ..models.incoterm import Incoterm
        from ..models.metadata import Metadata
        from ..models.money import Money
        from ..models.object_origin import ObjectOrigin
        from ..models.order_auto_acceptance import OrderAutoAcceptance
        from ..models.order_line import OrderLine
        from ..models.order_promise_revision import (
            OrderPromiseRevision,
        )
        from ..models.order_remainder_closure import (
            OrderRemainderClosure,
        )
        from ..models.payment_terms import PaymentTerms
        from ..models.source_values import SourceValues

        d = dict(src_dict)
        id = d.pop("id")

        object_ = cast(Literal["order"], d.pop("object"))
        if object_ != "order":
            raise ValueError(f"object must match const 'order', got '{object_}'")

        buyer_id = d.pop("buyer_id")

        supplier_id = d.pop("supplier_id")

        status = check_order_status(d.pop("status"))

        lines = []
        _lines = d.pop("lines")
        for lines_item_data in _lines:
            lines_item = OrderLine.from_dict(lines_item_data)

            lines.append(lines_item)

        currency = d.pop("currency")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        number = d.pop("number", UNSET)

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

        ship_to_location_id = d.pop("ship_to_location_id", UNSET)

        _requested_delivery_date = d.pop("requested_delivery_date", UNSET)
        requested_delivery_date: datetime.date | Unset
        if isinstance(_requested_delivery_date, Unset):
            requested_delivery_date = UNSET
        else:
            requested_delivery_date = datetime.date.fromisoformat(
                _requested_delivery_date
            )

        _promised_delivery_date = d.pop("promised_delivery_date", UNSET)
        promised_delivery_date: datetime.date | Unset
        if isinstance(_promised_delivery_date, Unset):
            promised_delivery_date = UNSET
        else:
            promised_delivery_date = datetime.date.fromisoformat(
                _promised_delivery_date
            )

        def _parse_trade_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        trade_id = _parse_trade_id(d.pop("trade_id", UNSET))

        _total = d.pop("total", UNSET)
        total: Money | Unset
        if isinstance(_total, Unset):
            total = UNSET
        else:
            total = Money.from_dict(_total)

        _channel = d.pop("channel", UNSET)
        channel: OrderChannel | Unset
        if isinstance(_channel, Unset):
            channel = UNSET
        else:
            channel = check_order_channel(_channel)

        rejection_reason = d.pop("rejection_reason", UNSET)

        acceptance_note = d.pop("acceptance_note", UNSET)

        cancellation_reason = d.pop("cancellation_reason", UNSET)

        _cancelled_by = d.pop("cancelled_by", UNSET)
        cancelled_by: OrderCancelledBy | Unset
        if isinstance(_cancelled_by, Unset):
            cancelled_by = UNSET
        else:
            cancelled_by = check_order_cancelled_by(_cancelled_by)

        def _parse_trading_terms_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        trading_terms_id = _parse_trading_terms_id(d.pop("trading_terms_id", UNSET))

        _payment_terms = d.pop("payment_terms", UNSET)
        payment_terms: PaymentTerms | Unset
        if isinstance(_payment_terms, Unset):
            payment_terms = UNSET
        else:
            payment_terms = PaymentTerms.from_dict(_payment_terms)

        _auto_acceptance = d.pop("auto_acceptance", UNSET)
        auto_acceptance: OrderAutoAcceptance | Unset
        if isinstance(_auto_acceptance, Unset):
            auto_acceptance = UNSET
        else:
            auto_acceptance = OrderAutoAcceptance.from_dict(_auto_acceptance)

        _invoice_basis = d.pop("invoice_basis", UNSET)
        invoice_basis: OrderInvoiceBasis | Unset
        if isinstance(_invoice_basis, Unset):
            invoice_basis = UNSET
        else:
            invoice_basis = check_order_invoice_basis(_invoice_basis)

        _remainder_closure = d.pop("remainder_closure", UNSET)
        remainder_closure: OrderRemainderClosure | Unset
        if isinstance(_remainder_closure, Unset):
            remainder_closure = UNSET
        else:
            remainder_closure = OrderRemainderClosure.from_dict(_remainder_closure)

        _incoterm = d.pop("incoterm", UNSET)
        incoterm: Incoterm | Unset
        if isinstance(_incoterm, Unset):
            incoterm = UNSET
        else:
            incoterm = Incoterm.from_dict(_incoterm)

        exchange_rate = d.pop("exchange_rate", UNSET)

        _exchange_rate_date = d.pop("exchange_rate_date", UNSET)
        exchange_rate_date: datetime.date | Unset
        if isinstance(_exchange_rate_date, Unset):
            exchange_rate_date = UNSET
        else:
            exchange_rate_date = datetime.date.fromisoformat(_exchange_rate_date)

        _promise_history = d.pop("promise_history", UNSET)
        promise_history: list[OrderPromiseRevision] | Unset = UNSET
        if _promise_history is not UNSET:
            promise_history = []
            for promise_history_item_data in _promise_history:
                promise_history_item = OrderPromiseRevision.from_dict(
                    promise_history_item_data
                )

                promise_history.append(promise_history_item)

        _custom_fields = d.pop("custom_fields", UNSET)
        custom_fields: CustomFields | Unset
        if isinstance(_custom_fields, Unset):
            custom_fields = UNSET
        else:
            custom_fields = CustomFields.from_dict(_custom_fields)

        _metadata = d.pop("metadata", UNSET)
        metadata: Metadata | Unset
        if isinstance(_metadata, Unset):
            metadata = UNSET
        else:
            metadata = Metadata.from_dict(_metadata)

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

        _updated_at = d.pop("updated_at", UNSET)
        updated_at: datetime.datetime | Unset
        if isinstance(_updated_at, Unset):
            updated_at = UNSET
        else:
            updated_at = datetime.datetime.fromisoformat(_updated_at)

        order = cls(
            id=id,
            object_=object_,
            buyer_id=buyer_id,
            supplier_id=supplier_id,
            status=status,
            lines=lines,
            currency=currency,
            created_at=created_at,
            number=number,
            buyer=buyer,
            supplier=supplier,
            ship_to_location_id=ship_to_location_id,
            requested_delivery_date=requested_delivery_date,
            promised_delivery_date=promised_delivery_date,
            trade_id=trade_id,
            total=total,
            channel=channel,
            rejection_reason=rejection_reason,
            acceptance_note=acceptance_note,
            cancellation_reason=cancellation_reason,
            cancelled_by=cancelled_by,
            trading_terms_id=trading_terms_id,
            payment_terms=payment_terms,
            auto_acceptance=auto_acceptance,
            invoice_basis=invoice_basis,
            remainder_closure=remainder_closure,
            incoterm=incoterm,
            exchange_rate=exchange_rate,
            exchange_rate_date=exchange_rate_date,
            promise_history=promise_history,
            custom_fields=custom_fields,
            metadata=metadata,
            origin=origin,
            source_values=source_values,
            updated_at=updated_at,
        )

        order.additional_properties = d
        return order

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
