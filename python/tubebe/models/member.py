# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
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

from ..models.member_identity_sync import MemberIdentitySync, check_member_identity_sync
from ..models.member_status import MemberStatus, check_member_status
from ..models.role import Role, check_role
from ..types import UNSET, Unset

T = TypeVar("T", bound="Member")


@_attrs_define
class Member:
    """A person in your organisation (a Tubebe ID account) with their roles."""

    id: str
    object_: Literal["member"]
    email: str
    """ The address the person was invited at (and signs in with). """
    roles: list[Role]
    status: MemberStatus
    """ removed: the person can no longer act for the organisation (from the next request on). """
    invitation_id: None | str
    """ The invitation the person accepted. """
    joined_at: datetime.datetime
    updated_at: datetime.datetime
    removed_at: datetime.datetime | Unset = UNSET
    identity_sync: MemberIdentitySync | Unset = UNSET
    """ After a removal: whether Tubebe ID has been updated (the person's account disabled, never deleted, and its
    organisation cleared; their sessions ended). A person still in another organisation (DS-225) keeps their account
    and sessions for it; if this was their home organisation, the home moves to another of theirs. pending when it
    could not be reached; the removal stands either way. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        object_ = self.object_

        email = self.email

        roles = []
        for componentsschemas_roles_item_data in self.roles:
            componentsschemas_roles_item: str = componentsschemas_roles_item_data
            roles.append(componentsschemas_roles_item)

        status: str = self.status

        invitation_id: None | str
        invitation_id = self.invitation_id

        joined_at = self.joined_at.isoformat()

        updated_at = self.updated_at.isoformat()

        removed_at: str | Unset = UNSET
        if not isinstance(self.removed_at, Unset):
            removed_at = self.removed_at.isoformat()

        identity_sync: str | Unset = UNSET
        if not isinstance(self.identity_sync, Unset):
            identity_sync = self.identity_sync

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "object": object_,
                "email": email,
                "roles": roles,
                "status": status,
                "invitation_id": invitation_id,
                "joined_at": joined_at,
                "updated_at": updated_at,
            }
        )
        if removed_at is not UNSET:
            field_dict["removed_at"] = removed_at
        if identity_sync is not UNSET:
            field_dict["identity_sync"] = identity_sync

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        object_ = cast(Literal["member"], d.pop("object"))
        if object_ != "member":
            raise ValueError(f"object must match const 'member', got '{object_}'")

        email = d.pop("email")

        roles = []
        _roles = d.pop("roles")
        for componentsschemas_roles_item_data in _roles:
            componentsschemas_roles_item = check_role(componentsschemas_roles_item_data)

            roles.append(componentsschemas_roles_item)

        status = check_member_status(d.pop("status"))

        def _parse_invitation_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        invitation_id = _parse_invitation_id(d.pop("invitation_id"))

        joined_at = datetime.datetime.fromisoformat(d.pop("joined_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        _removed_at = d.pop("removed_at", UNSET)
        removed_at: datetime.datetime | Unset
        if isinstance(_removed_at, Unset):
            removed_at = UNSET
        else:
            removed_at = datetime.datetime.fromisoformat(_removed_at)

        _identity_sync = d.pop("identity_sync", UNSET)
        identity_sync: MemberIdentitySync | Unset
        if isinstance(_identity_sync, Unset):
            identity_sync = UNSET
        else:
            identity_sync = check_member_identity_sync(_identity_sync)

        member = cls(
            id=id,
            object_=object_,
            email=email,
            roles=roles,
            status=status,
            invitation_id=invitation_id,
            joined_at=joined_at,
            updated_at=updated_at,
            removed_at=removed_at,
            identity_sync=identity_sync,
        )

        member.additional_properties = d
        return member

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
