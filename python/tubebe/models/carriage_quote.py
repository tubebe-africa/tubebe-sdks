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

from ..models.carriage_quote_decline_reason import (
    CarriageQuoteDeclineReason,
    check_carriage_quote_decline_reason,
)
from ..models.carriage_quote_requested_by import (
    CarriageQuoteRequestedBy,
    check_carriage_quote_requested_by,
)
from ..models.carriage_quote_status import (
    CarriageQuoteStatus,
    check_carriage_quote_status,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.carriage_price import CarriagePrice


T = TypeVar("T", bound="CarriageQuote")


@_attrs_define
class CarriageQuote:
    """A quote for carrying one shipment, between its shipper and its carrier. Only those two organisations read it: the
    consignee and every other organisation get 404 and an empty list.

    """

    id: str
    object_: Literal["carriage_quote"]
    shipment_id: str
    shipper_id: str
    carrier_id: str
    status: CarriageQuoteStatus
    """ requested (no price yet), sent (priced by the carrier), accepted, declined (by the shipper), withdrawn (by
    the carrier), superseded (the carrier sent a revision), expired (a sent quote whose valid_until has passed).
    Clients must tolerate new values. """
    requested_by: CarriageQuoteRequestedBy
    """ Which party asked for the quote. """
    requested_at: datetime.datetime
    supersedes_quote_id: None | str
    """ The quote this revision replaced. """
    superseded_by_quote_id: None | str
    """ The revision that replaced this quote. """
    price: CarriagePrice | None
    """ Null until the carrier sends the quote. """
    valid_until: datetime.datetime | None
    """ Set by the carrier; the quote cannot be accepted from then on. """
    sent_at: datetime.datetime | None
    closed_at: datetime.datetime | None
    """ When it was accepted, declined, withdrawn, superseded or closed as expired. """
    decline_reason: CarriageQuoteDeclineReason | None
    updated_at: datetime.datetime
    calculation_id: str | Unset = UNSET
    """ The carrier's calculation the price came from: in the carrier's responses only, for its own audit. Never
    shown to the shipper. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.carriage_price import CarriagePrice

        id = self.id

        object_ = self.object_

        shipment_id = self.shipment_id

        shipper_id = self.shipper_id

        carrier_id = self.carrier_id

        status: str = self.status

        requested_by: str = self.requested_by

        requested_at = self.requested_at.isoformat()

        supersedes_quote_id: None | str
        supersedes_quote_id = self.supersedes_quote_id

        superseded_by_quote_id: None | str
        superseded_by_quote_id = self.superseded_by_quote_id

        price: dict[str, Any] | None
        if isinstance(self.price, CarriagePrice):
            price = self.price.to_dict()
        else:
            price = self.price

        valid_until: None | str
        if isinstance(self.valid_until, datetime.datetime):
            valid_until = self.valid_until.isoformat()
        else:
            valid_until = self.valid_until

        sent_at: None | str
        if isinstance(self.sent_at, datetime.datetime):
            sent_at = self.sent_at.isoformat()
        else:
            sent_at = self.sent_at

        closed_at: None | str
        if isinstance(self.closed_at, datetime.datetime):
            closed_at = self.closed_at.isoformat()
        else:
            closed_at = self.closed_at

        decline_reason: None | str
        if isinstance(self.decline_reason, str):
            decline_reason = self.decline_reason
        else:
            decline_reason = self.decline_reason

        updated_at = self.updated_at.isoformat()

        calculation_id = self.calculation_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "object": object_,
                "shipment_id": shipment_id,
                "shipper_id": shipper_id,
                "carrier_id": carrier_id,
                "status": status,
                "requested_by": requested_by,
                "requested_at": requested_at,
                "supersedes_quote_id": supersedes_quote_id,
                "superseded_by_quote_id": superseded_by_quote_id,
                "price": price,
                "valid_until": valid_until,
                "sent_at": sent_at,
                "closed_at": closed_at,
                "decline_reason": decline_reason,
                "updated_at": updated_at,
            }
        )
        if calculation_id is not UNSET:
            field_dict["calculation_id"] = calculation_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.carriage_price import CarriagePrice

        d = dict(src_dict)
        id = d.pop("id")

        object_ = cast(Literal["carriage_quote"], d.pop("object"))
        if object_ != "carriage_quote":
            raise ValueError(
                f"object must match const 'carriage_quote', got '{object_}'"
            )

        shipment_id = d.pop("shipment_id")

        shipper_id = d.pop("shipper_id")

        carrier_id = d.pop("carrier_id")

        status = check_carriage_quote_status(d.pop("status"))

        requested_by = check_carriage_quote_requested_by(d.pop("requested_by"))

        requested_at = datetime.datetime.fromisoformat(d.pop("requested_at"))

        def _parse_supersedes_quote_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        supersedes_quote_id = _parse_supersedes_quote_id(d.pop("supersedes_quote_id"))

        def _parse_superseded_by_quote_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        superseded_by_quote_id = _parse_superseded_by_quote_id(
            d.pop("superseded_by_quote_id")
        )

        def _parse_price(data: object) -> CarriagePrice | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                price_type_0 = CarriagePrice.from_dict(data)

                return price_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CarriagePrice | None, data)

        price = _parse_price(d.pop("price"))

        def _parse_valid_until(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                valid_until_type_0 = datetime.datetime.fromisoformat(data)

                return valid_until_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        valid_until = _parse_valid_until(d.pop("valid_until"))

        def _parse_sent_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                sent_at_type_0 = datetime.datetime.fromisoformat(data)

                return sent_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        sent_at = _parse_sent_at(d.pop("sent_at"))

        def _parse_closed_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                closed_at_type_0 = datetime.datetime.fromisoformat(data)

                return closed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        closed_at = _parse_closed_at(d.pop("closed_at"))

        def _parse_decline_reason(data: object) -> CarriageQuoteDeclineReason | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                decline_reason_type_0 = check_carriage_quote_decline_reason(data)

                return decline_reason_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CarriageQuoteDeclineReason | None, data)

        decline_reason = _parse_decline_reason(d.pop("decline_reason"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        calculation_id = d.pop("calculation_id", UNSET)

        carriage_quote = cls(
            id=id,
            object_=object_,
            shipment_id=shipment_id,
            shipper_id=shipper_id,
            carrier_id=carrier_id,
            status=status,
            requested_by=requested_by,
            requested_at=requested_at,
            supersedes_quote_id=supersedes_quote_id,
            superseded_by_quote_id=superseded_by_quote_id,
            price=price,
            valid_until=valid_until,
            sent_at=sent_at,
            closed_at=closed_at,
            decline_reason=decline_reason,
            updated_at=updated_at,
            calculation_id=calculation_id,
        )

        carriage_quote.additional_properties = d
        return carriage_quote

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
