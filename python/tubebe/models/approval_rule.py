# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.approval_action import ApprovalAction, check_approval_action
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.approval_amount_band import ApprovalAmountBand


T = TypeVar("T", bound="ApprovalRule")


@_attrs_define
class ApprovalRule:
    """How many distinct approvers an action needs: approvals_required at any amount (0: none below the first band), or
    more at or above an amount band in the action's currency. The highest that applies counts. A request always needs at
    least one approver, and AI agents' A3 calls always need an approval.

    """

    action: ApprovalAction
    """ A gateable action: invoice.issue (POST /invoices/{id}/issue), trading_terms.create (POST /trading-terms),
    trading_terms.update (PATCH /trading-terms/{id}), trading_terms.end (POST /trading-terms/{id}/end),
    webhook_endpoint.create (POST /webhook-endpoints), webhook_endpoint.update (PATCH /webhook-endpoints/{id}),
    webhook_endpoint.delete (DELETE /webhook-endpoints/{id}), approval_policy.update (PATCH /approval-policy, when
    it loosens the policy), payment.create (POST /payments), payment_instruction.create (POST
    /payments/{id}/instructions), payment.cash_declare (POST /payments/{id}/cash-declarations),
    payment.confirm_receipt (POST /payments/{id}/confirm-receipt), payment_destination.create (POST /payment-
    destinations), payment_destination.change (POST /payment-destinations/{id}/versions). payment.create,
    payment_instruction.create, payment.cash_declare and payment_destination.change always need one (Tubebe Rail,
    R2-B.1, ADR-RAIL-07). New actions may be added. """
    approvals_required: int | Unset = 1
    """ 0 only with amount_bands (an approval only above an amount). """
    amount_bands: list[ApprovalAmountBand] | Unset = UNSET
    """ Only for actions with an amount_basis. Each band asks for more than approvals_required; within a currency a
    higher threshold asks for more approvers. """

    def to_dict(self) -> dict[str, Any]:
        action: str = self.action

        approvals_required = self.approvals_required

        amount_bands: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.amount_bands, Unset):
            amount_bands = []
            for amount_bands_item_data in self.amount_bands:
                amount_bands_item = amount_bands_item_data.to_dict()
                amount_bands.append(amount_bands_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "action": action,
            }
        )
        if approvals_required is not UNSET:
            field_dict["approvals_required"] = approvals_required
        if amount_bands is not UNSET:
            field_dict["amount_bands"] = amount_bands

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.approval_amount_band import ApprovalAmountBand

        d = dict(src_dict)
        action = check_approval_action(d.pop("action"))

        approvals_required = d.pop("approvals_required", UNSET)

        _amount_bands = d.pop("amount_bands", UNSET)
        amount_bands: list[ApprovalAmountBand] | Unset = UNSET
        if _amount_bands is not UNSET:
            amount_bands = []
            for amount_bands_item_data in _amount_bands:
                amount_bands_item = ApprovalAmountBand.from_dict(amount_bands_item_data)

                amount_bands.append(amount_bands_item)

        approval_rule = cls(
            action=action,
            approvals_required=approvals_required,
            amount_bands=amount_bands,
        )

        return approval_rule
