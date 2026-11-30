# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.delivery_price_line_component import (
    DeliveryPriceLineComponent,
    check_delivery_price_line_component,
)

if TYPE_CHECKING:
    from ..models.money import Money


T = TypeVar("T", bound="DeliveryPriceLine")


@_attrs_define
class DeliveryPriceLine:
    component: DeliveryPriceLineComponent
    """ Clients must tolerate new values. """
    rule: str
    """ How the line was worked out, from your card, in words. """
    amount: Money
    """ A monetary amount. `amount` is a decimal string, never a float. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        component: str = self.component

        rule = self.rule

        amount = self.amount.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "component": component,
                "rule": rule,
                "amount": amount,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.money import Money

        d = dict(src_dict)
        component = check_delivery_price_line_component(d.pop("component"))

        rule = d.pop("rule")

        amount = Money.from_dict(d.pop("amount"))

        delivery_price_line = cls(
            component=component,
            rule=rule,
            amount=amount,
        )

        delivery_price_line.additional_properties = d
        return delivery_price_line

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
