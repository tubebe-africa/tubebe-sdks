# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.funding_method import FundingMethod, check_funding_method

if TYPE_CHECKING:
    from ..models.money import Money


T = TypeVar("T", bound="MethodTotal")


@_attrs_define
class MethodTotal:
    method: FundingMethod
    """ How a fee is paid (ADR-REV-02): it selects the rate row in the approved price version. Clients must tolerate
    new values. """
    amount: Money
    """ A monetary amount. `amount` is a decimal string, never a float. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        method: str = self.method

        amount = self.amount.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "method": method,
                "amount": amount,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.money import Money

        d = dict(src_dict)
        method = check_funding_method(d.pop("method"))

        amount = Money.from_dict(d.pop("amount"))

        method_total = cls(
            method=method,
            amount=amount,
        )

        method_total.additional_properties = d
        return method_total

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
