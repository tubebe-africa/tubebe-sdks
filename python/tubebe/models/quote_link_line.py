# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.quote_link_line_kind import QuoteLinkLineKind, check_quote_link_line_kind
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.money import Money


T = TypeVar("T", bound="QuoteLinkLine")


@_attrs_define
class QuoteLinkLine:
    kind: QuoteLinkLineKind
    """ plan_fee: the plan's monthly fee. usage: what the month's volumes cost. addon: an extra beyond the plan.
    included: a feature the plan includes, at 0. not_available: an option the plan does not offer. commitment_topup:
    the Enterprise minimum's shortfall. revenue_share: agreed per contract, no amount. """
    label: str
    quantity: str
    """ A month's quantity, as a decimal string. """
    amount: Money | Unset = UNSET
    """ A monetary amount. `amount` is a decimal string, never a float. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        kind: str = self.kind

        label = self.label

        quantity = self.quantity

        amount: dict[str, Any] | Unset = UNSET
        if not isinstance(self.amount, Unset):
            amount = self.amount.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "kind": kind,
                "label": label,
                "quantity": quantity,
            }
        )
        if amount is not UNSET:
            field_dict["amount"] = amount

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.money import Money

        d = dict(src_dict)
        kind = check_quote_link_line_kind(d.pop("kind"))

        label = d.pop("label")

        quantity = d.pop("quantity")

        _amount = d.pop("amount", UNSET)
        amount: Money | Unset
        if isinstance(_amount, Unset):
            amount = UNSET
        else:
            amount = Money.from_dict(_amount)

        quote_link_line = cls(
            kind=kind,
            label=label,
            quantity=quantity,
            amount=amount,
        )

        quote_link_line.additional_properties = d
        return quote_link_line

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
