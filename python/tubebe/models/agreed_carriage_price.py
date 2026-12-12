# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

if TYPE_CHECKING:
    from ..models.delivery_price_vat import DeliveryPriceVAT
    from ..models.money import Money


T = TypeVar("T", bound="AgreedCarriagePrice")


@_attrs_define
class AgreedCarriagePrice:
    """The price of the carriage quote the shipper accepted. It never changes: a later rate card version does not touch it.
    Shown to the shipment's shipper and carrier only.

    """

    quote_id: str
    subtotal: Money
    """ A monetary amount. `amount` is a decimal string, never a float. """
    vat: DeliveryPriceVAT
    total: Money
    """ A monetary amount. `amount` is a decimal string, never a float. """
    agreed_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        quote_id = self.quote_id

        subtotal = self.subtotal.to_dict()

        vat = self.vat.to_dict()

        total = self.total.to_dict()

        agreed_at = self.agreed_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "quote_id": quote_id,
                "subtotal": subtotal,
                "vat": vat,
                "total": total,
                "agreed_at": agreed_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.delivery_price_vat import DeliveryPriceVAT
        from ..models.money import Money

        d = dict(src_dict)
        quote_id = d.pop("quote_id")

        subtotal = Money.from_dict(d.pop("subtotal"))

        vat = DeliveryPriceVAT.from_dict(d.pop("vat"))

        total = Money.from_dict(d.pop("total"))

        agreed_at = datetime.datetime.fromisoformat(d.pop("agreed_at"))

        agreed_carriage_price = cls(
            quote_id=quote_id,
            subtotal=subtotal,
            vat=vat,
            total=total,
            agreed_at=agreed_at,
        )

        agreed_carriage_price.additional_properties = d
        return agreed_carriage_price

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
