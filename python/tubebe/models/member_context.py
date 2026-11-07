# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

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

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.member import Member
    from ..models.own_recipient import OwnRecipient


T = TypeVar("T", bound="MemberContext")


@_attrs_define
class MemberContext:
    """The signed-in person's own membership and what they may do now: effective_scopes is the token's scopes within the
    person's roles and the organisation's contract (the Workspace shows the areas these unlock).

    """

    object_: Literal["member_context"]
    member: Member
    """ A person in your organisation (a Tubebe ID account) with their roles. """
    effective_scopes: list[str]
    may_decide_approvals: bool
    """ Whether approvals go to this person (finance and admin; DS-215). """
    recipient: None | OwnRecipient | Unset = UNSET
    """ The organisation's own registration as a recipient of shared data (Sharing, DS-226, DS-228), or null when it
    is not a registered recipient or Sharing is off in this environment. The Workspace shows a recipient its own
    menu and dashboard (DS-231); the shared reads enforce access regardless. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.own_recipient import OwnRecipient

        object_ = self.object_

        member = self.member.to_dict()

        effective_scopes = self.effective_scopes

        may_decide_approvals = self.may_decide_approvals

        recipient: dict[str, Any] | None | Unset
        if isinstance(self.recipient, Unset):
            recipient = UNSET
        elif isinstance(self.recipient, OwnRecipient):
            recipient = self.recipient.to_dict()
        else:
            recipient = self.recipient

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "member": member,
                "effective_scopes": effective_scopes,
                "may_decide_approvals": may_decide_approvals,
            }
        )
        if recipient is not UNSET:
            field_dict["recipient"] = recipient

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.member import Member
        from ..models.own_recipient import OwnRecipient

        d = dict(src_dict)
        object_ = cast(Literal["member_context"], d.pop("object"))
        if object_ != "member_context":
            raise ValueError(
                f"object must match const 'member_context', got '{object_}'"
            )

        member = Member.from_dict(d.pop("member"))

        effective_scopes = cast(list[str], d.pop("effective_scopes"))

        may_decide_approvals = d.pop("may_decide_approvals")

        def _parse_recipient(data: object) -> None | OwnRecipient | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                recipient_type_1 = OwnRecipient.from_dict(data)

                return recipient_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | OwnRecipient | Unset, data)

        recipient = _parse_recipient(d.pop("recipient", UNSET))

        member_context = cls(
            object_=object_,
            member=member,
            effective_scopes=effective_scopes,
            may_decide_approvals=may_decide_approvals,
            recipient=recipient,
        )

        member_context.additional_properties = d
        return member_context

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
