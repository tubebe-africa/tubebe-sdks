# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.action_class import ActionClass, check_action_class
from ..models.approval_action import ApprovalAction, check_approval_action
from ..models.approval_policy_action_method import (
    ApprovalPolicyActionMethod,
    check_approval_policy_action_method,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="ApprovalPolicyAction")


@_attrs_define
class ApprovalPolicyAction:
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
    action_class: ActionClass
    """ AI Action Class (AI Action Policy §3): a0 search, a1 recommend, a2 draft, a3 legal/financial/egress, a4
    destructive or security. """
    method: ApprovalPolicyActionMethod
    path: str
    scope: str
    timeout_hours: int
    """ How long a request waits for a decision, and an approval for its use (DS-067). """
    required: bool
    """ Whether this organisation has a rule for it (an approval at every amount, or above an amount band). """
    selectable: bool | Unset = UNSET
    """ false for approval_policy.update, which is gated automatically whenever a change loosens the policy. """
    amount_basis: None | str | Unset = UNSET
    """ The amount a rule's amount_bands are compared with; null when the action has no amount (amount bands are
    then refused). """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        action: str = self.action

        action_class: str = self.action_class

        method: str = self.method

        path = self.path

        scope = self.scope

        timeout_hours = self.timeout_hours

        required = self.required

        selectable = self.selectable

        amount_basis: None | str | Unset
        if isinstance(self.amount_basis, Unset):
            amount_basis = UNSET
        else:
            amount_basis = self.amount_basis

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "action": action,
                "action_class": action_class,
                "method": method,
                "path": path,
                "scope": scope,
                "timeout_hours": timeout_hours,
                "required": required,
            }
        )
        if selectable is not UNSET:
            field_dict["selectable"] = selectable
        if amount_basis is not UNSET:
            field_dict["amount_basis"] = amount_basis

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        action = check_approval_action(d.pop("action"))

        action_class = check_action_class(d.pop("action_class"))

        method = check_approval_policy_action_method(d.pop("method"))

        path = d.pop("path")

        scope = d.pop("scope")

        timeout_hours = d.pop("timeout_hours")

        required = d.pop("required")

        selectable = d.pop("selectable", UNSET)

        def _parse_amount_basis(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        amount_basis = _parse_amount_basis(d.pop("amount_basis", UNSET))

        approval_policy_action = cls(
            action=action,
            action_class=action_class,
            method=method,
            path=path,
            scope=scope,
            timeout_hours=timeout_hours,
            required=required,
            selectable=selectable,
            amount_basis=amount_basis,
        )

        approval_policy_action.additional_properties = d
        return approval_policy_action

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
