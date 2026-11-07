# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

if TYPE_CHECKING:
    from ..models.money import Money


T = TypeVar("T", bound="ApprovalAmountBand")


@_attrs_define
class ApprovalAmountBand:
    """At or above min_amount (inclusive, in its currency) the action needs approvals_required distinct approvers. The
    currency must be one Tubebe supports (otherwise 422 unsupported_currency) and the amount exact to its minor unit.

    """

    min_amount: Money
    """ A monetary amount. `amount` is a decimal string, never a float. """
    approvals_required: int

    def to_dict(self) -> dict[str, Any]:
        min_amount = self.min_amount.to_dict()

        approvals_required = self.approvals_required

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "min_amount": min_amount,
                "approvals_required": approvals_required,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.money import Money

        d = dict(src_dict)
        min_amount = Money.from_dict(d.pop("min_amount"))

        approvals_required = d.pop("approvals_required")

        approval_amount_band = cls(
            min_amount=min_amount,
            approvals_required=approvals_required,
        )

        return approval_amount_band
