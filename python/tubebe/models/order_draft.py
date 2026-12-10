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

from ..models.order_draft_origin import OrderDraftOrigin, check_order_draft_origin
from ..models.order_draft_state import OrderDraftState, check_order_draft_state

if TYPE_CHECKING:
    from ..models.order_draft_line import OrderDraftLine


T = TypeVar("T", bound="OrderDraft")


@_attrs_define
class OrderDraft:
    """An order a buyer has saved and not placed. It belongs to the buying organisation: every member who may read orders
    sees it, and every member who may write orders may change, confirm or discard it. The supplier never sees it. A
    draft is not an order: it has no number and no price, nothing is reserved and no event is emitted. The order is
    priced when the draft is confirmed.

    """

    id: str
    object_: Literal["order_draft"]
    buyer_id: str
    """ Your organisation. """
    supplier_id: str
    ship_to_location_id: None | str
    """ The outlet of yours the order is for; null when none is chosen. """
    currency: str
    requested_delivery_date: datetime.date | None
    lines: list[OrderDraftLine]
    version: int
    """ Raised by every change. Send it back with a change or a confirm. """
    state: OrderDraftState
    """ open: it can be changed, confirmed or discarded. committed: it was placed as the order in order_id.
    discarded: someone discarded it. expired: it passed expires_at without a change; it can only be discarded.
    Clients must tolerate new values. """
    order_id: None | str
    """ The order the draft was placed as; null until it is committed. """
    origin: OrderDraftOrigin
    """ Where the draft was started: workspace (a person signed in to Tubebe) or api (a machine client). Derived
    from the caller, never from the request body. Clients must tolerate new values. """
    created_by: str
    """ Who started the draft: the membership ID of the person in your organisation, or client:<id> for a machine
    client. """
    updated_by: str
    """ Who last changed, confirmed or discarded it, as created_by. """
    expires_at: datetime.datetime
    """ 14 days after the last change. Past it, an open draft is expired. """
    created_at: datetime.datetime
    updated_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        object_ = self.object_

        buyer_id = self.buyer_id

        supplier_id = self.supplier_id

        ship_to_location_id: None | str
        ship_to_location_id = self.ship_to_location_id

        currency = self.currency

        requested_delivery_date: None | str
        if isinstance(self.requested_delivery_date, datetime.date):
            requested_delivery_date = self.requested_delivery_date.isoformat()
        else:
            requested_delivery_date = self.requested_delivery_date

        lines = []
        for lines_item_data in self.lines:
            lines_item = lines_item_data.to_dict()
            lines.append(lines_item)

        version = self.version

        state: str = self.state

        order_id: None | str
        order_id = self.order_id

        origin: str = self.origin

        created_by = self.created_by

        updated_by = self.updated_by

        expires_at = self.expires_at.isoformat()

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "object": object_,
                "buyer_id": buyer_id,
                "supplier_id": supplier_id,
                "ship_to_location_id": ship_to_location_id,
                "currency": currency,
                "requested_delivery_date": requested_delivery_date,
                "lines": lines,
                "version": version,
                "state": state,
                "order_id": order_id,
                "origin": origin,
                "created_by": created_by,
                "updated_by": updated_by,
                "expires_at": expires_at,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.order_draft_line import OrderDraftLine

        d = dict(src_dict)
        id = d.pop("id")

        object_ = cast(Literal["order_draft"], d.pop("object"))
        if object_ != "order_draft":
            raise ValueError(f"object must match const 'order_draft', got '{object_}'")

        buyer_id = d.pop("buyer_id")

        supplier_id = d.pop("supplier_id")

        def _parse_ship_to_location_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        ship_to_location_id = _parse_ship_to_location_id(d.pop("ship_to_location_id"))

        currency = d.pop("currency")

        def _parse_requested_delivery_date(data: object) -> datetime.date | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                requested_delivery_date_type_0 = datetime.date.fromisoformat(data)

                return requested_delivery_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None, data)

        requested_delivery_date = _parse_requested_delivery_date(
            d.pop("requested_delivery_date")
        )

        lines = []
        _lines = d.pop("lines")
        for lines_item_data in _lines:
            lines_item = OrderDraftLine.from_dict(lines_item_data)

            lines.append(lines_item)

        version = d.pop("version")

        state = check_order_draft_state(d.pop("state"))

        def _parse_order_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        order_id = _parse_order_id(d.pop("order_id"))

        origin = check_order_draft_origin(d.pop("origin"))

        created_by = d.pop("created_by")

        updated_by = d.pop("updated_by")

        expires_at = datetime.datetime.fromisoformat(d.pop("expires_at"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        order_draft = cls(
            id=id,
            object_=object_,
            buyer_id=buyer_id,
            supplier_id=supplier_id,
            ship_to_location_id=ship_to_location_id,
            currency=currency,
            requested_delivery_date=requested_delivery_date,
            lines=lines,
            version=version,
            state=state,
            order_id=order_id,
            origin=origin,
            created_by=created_by,
            updated_by=updated_by,
            expires_at=expires_at,
            created_at=created_at,
            updated_at=updated_at,
        )

        order_draft.additional_properties = d
        return order_draft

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
