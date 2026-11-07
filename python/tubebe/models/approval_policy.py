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

from ..models.approval_action import ApprovalAction, check_approval_action
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.approval_policy_action import ApprovalPolicyAction
    from ..models.approval_rule import ApprovalRule


T = TypeVar("T", bound="ApprovalPolicy")


@_attrs_define
class ApprovalPolicy:
    """The organisation's approval policy: which gateable actions need an approval (default none), from how many distinct
    approvers and above which amounts (rules). Agent credentials need one for every A3 action regardless (AI-3.1).
    Tightening applies at once; loosening (an action removed, a lower quorum, a higher or removed threshold) is itself
    an approval (approval_policy.update) by a second principal.

    """

    object_: Literal["approval_policy"]
    enabled: bool
    """ true when at least one action has a rule. """
    required_actions: list[ApprovalAction]
    """ The actions that have a rule (see rules for how many approvers and above which amounts). """
    rules: list[ApprovalRule]
    """ One per action that needs an approval, sorted by action; amount_bands sorted by currency and amount. """
    actions: list[ApprovalPolicyAction]
    """ Every gateable action, with its class, operation, scope and timeout. """
    version: int
    """ 0 until the policy is first set. """
    updated_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_

        enabled = self.enabled

        required_actions = []
        for required_actions_item_data in self.required_actions:
            required_actions_item: str = required_actions_item_data
            required_actions.append(required_actions_item)

        rules = []
        for rules_item_data in self.rules:
            rules_item = rules_item_data.to_dict()
            rules.append(rules_item)

        actions = []
        for actions_item_data in self.actions:
            actions_item = actions_item_data.to_dict()
            actions.append(actions_item)

        version = self.version

        updated_at: None | str | Unset
        if isinstance(self.updated_at, Unset):
            updated_at = UNSET
        elif isinstance(self.updated_at, datetime.datetime):
            updated_at = self.updated_at.isoformat()
        else:
            updated_at = self.updated_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "enabled": enabled,
                "required_actions": required_actions,
                "rules": rules,
                "actions": actions,
                "version": version,
            }
        )
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.approval_policy_action import (
            ApprovalPolicyAction,
        )
        from ..models.approval_rule import ApprovalRule

        d = dict(src_dict)
        object_ = cast(Literal["approval_policy"], d.pop("object"))
        if object_ != "approval_policy":
            raise ValueError(
                f"object must match const 'approval_policy', got '{object_}'"
            )

        enabled = d.pop("enabled")

        required_actions = []
        _required_actions = d.pop("required_actions")
        for required_actions_item_data in _required_actions:
            required_actions_item = check_approval_action(required_actions_item_data)

            required_actions.append(required_actions_item)

        rules = []
        _rules = d.pop("rules")
        for rules_item_data in _rules:
            rules_item = ApprovalRule.from_dict(rules_item_data)

            rules.append(rules_item)

        actions = []
        _actions = d.pop("actions")
        for actions_item_data in _actions:
            actions_item = ApprovalPolicyAction.from_dict(actions_item_data)

            actions.append(actions_item)

        version = d.pop("version")

        def _parse_updated_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                updated_at_type_0 = datetime.datetime.fromisoformat(data)

                return updated_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        updated_at = _parse_updated_at(d.pop("updated_at", UNSET))

        approval_policy = cls(
            object_=object_,
            enabled=enabled,
            required_actions=required_actions,
            rules=rules,
            actions=actions,
            version=version,
            updated_at=updated_at,
        )

        approval_policy.additional_properties = d
        return approval_policy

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
