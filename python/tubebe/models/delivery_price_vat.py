# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

if TYPE_CHECKING:
    from ..models.money import Money


T = TypeVar("T", bound="DeliveryPriceVAT")


@_attrs_define
class DeliveryPriceVAT:
    registered: bool
    rate_percent: None | str
    amount: Money
    """ A monetary amount. `amount` is a decimal string, never a float. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        registered = self.registered

        rate_percent: None | str
        rate_percent = self.rate_percent

        amount = self.amount.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "registered": registered,
                "rate_percent": rate_percent,
                "amount": amount,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.money import Money

        d = dict(src_dict)
        registered = d.pop("registered")

        def _parse_rate_percent(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        rate_percent = _parse_rate_percent(d.pop("rate_percent"))

        amount = Money.from_dict(d.pop("amount"))

        delivery_price_vat = cls(
            registered=registered,
            rate_percent=rate_percent,
            amount=amount,
        )

        delivery_price_vat.additional_properties = d
        return delivery_price_vat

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
