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
    from ..models.approval_rule import ApprovalRule


T = TypeVar("T", bound="ApprovalPolicyUpdate")


@_attrs_define
class ApprovalPolicyUpdate:
    """Exactly one of required_actions (the short form) or rules."""

    required_actions: list[ApprovalAction] | Unset = UNSET
    """ The full set of actions that need one approver at any amount (approval_policy.update cannot be listed): the
    same as rules with approvals_required 1 and no bands. An empty list switches approvals off. """
    rules: list[ApprovalRule] | Unset = UNSET
    """ The full set of rules (one per action; approval_policy.update cannot be listed). An empty list switches
    approvals off. """

    def to_dict(self) -> dict[str, Any]:
        required_actions: list[str] | Unset = UNSET
        if not isinstance(self.required_actions, Unset):
            required_actions = []
            for required_actions_item_data in self.required_actions:
                required_actions_item: str = required_actions_item_data
                required_actions.append(required_actions_item)

        rules: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.rules, Unset):
            rules = []
            for rules_item_data in self.rules:
                rules_item = rules_item_data.to_dict()
                rules.append(rules_item)

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if required_actions is not UNSET:
            field_dict["required_actions"] = required_actions
        if rules is not UNSET:
            field_dict["rules"] = rules

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.approval_rule import ApprovalRule

        d = dict(src_dict)
        _required_actions = d.pop("required_actions", UNSET)
        required_actions: list[ApprovalAction] | Unset = UNSET
        if _required_actions is not UNSET:
            required_actions = []
            for required_actions_item_data in _required_actions:
                required_actions_item = check_approval_action(
                    required_actions_item_data
                )

                required_actions.append(required_actions_item)

        _rules = d.pop("rules", UNSET)
        rules: list[ApprovalRule] | Unset = UNSET
        if _rules is not UNSET:
            rules = []
            for rules_item_data in _rules:
                rules_item = ApprovalRule.from_dict(rules_item_data)

                rules.append(rules_item)

        approval_policy_update = cls(
            required_actions=required_actions,
            rules=rules,
        )

        return approval_policy_update
