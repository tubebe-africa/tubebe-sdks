# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import (
    Any,
    Literal,
    TypeVar,
    cast,
)

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.invitation_acceptance_next_step import (
    InvitationAcceptanceNextStep,
    check_invitation_acceptance_next_step,
)

T = TypeVar("T", bound="InvitationAcceptance")


@_attrs_define
class InvitationAcceptance:
    object_: Literal["invitation_acceptance"]
    invitation_id: str
    organization_id: str
    member_id: str
    next_step: InvitationAcceptanceNextStep
    """ check_email: Tubebe ID has e-mailed the set-up link to the invited address (verify it, choose a password,
    enrol an authenticator), then sign in. sign_in: the account is ready. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_

        invitation_id = self.invitation_id

        organization_id = self.organization_id

        member_id = self.member_id

        next_step: str = self.next_step

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "invitation_id": invitation_id,
                "organization_id": organization_id,
                "member_id": member_id,
                "next_step": next_step,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        object_ = cast(Literal["invitation_acceptance"], d.pop("object"))
        if object_ != "invitation_acceptance":
            raise ValueError(
                f"object must match const 'invitation_acceptance', got '{object_}'"
            )

        invitation_id = d.pop("invitation_id")

        organization_id = d.pop("organization_id")

        member_id = d.pop("member_id")

        next_step = check_invitation_acceptance_next_step(d.pop("next_step"))

        invitation_acceptance = cls(
            object_=object_,
            invitation_id=invitation_id,
            organization_id=organization_id,
            member_id=member_id,
            next_step=next_step,
        )

        invitation_acceptance.additional_properties = d
        return invitation_acceptance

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
