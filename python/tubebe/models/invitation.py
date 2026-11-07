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

from ..models.invitation_delivery import InvitationDelivery, check_invitation_delivery
from ..models.invitation_invited_by import (
    InvitationInvitedBy,
    check_invitation_invited_by,
)
from ..models.invitation_status import InvitationStatus, check_invitation_status
from ..models.role import Role, check_role
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.invitation_email_delivery import InvitationEmailDelivery


T = TypeVar("T", bound="Invitation")


@_attrs_define
class Invitation:
    """An invitation to join your organisation with roles. It can be accepted once, until expires_at; a pending invitation
    past its expiry shows as expired.

    """

    id: str
    object_: Literal["invitation"]
    email: str
    roles: list[Role]
    status: InvitationStatus
    expires_at: datetime.datetime
    invited_by: InvitationInvitedBy
    """ member: an administrator of your organisation; staff: Tubebe (the first administrator, DS-214). """
    created_at: datetime.datetime
    accepted_at: datetime.datetime | Unset = UNSET
    member_id: str | Unset = UNSET
    revoked_at: datetime.datetime | Unset = UNSET
    accept_url: str | Unset = UNSET
    """ Only in the first answer that creates the invitation: the single-use link to pass on to the person (the
    token is in the fragment). Never shown again: Tubebe keeps only the token's hash, and an idempotent replay of
    the create (same Idempotency-Key, Idempotent-Replayed: true) does not repeat it and carries accept_url_withheld
    instead. Revoke and invite again if it is lost. """
    accept_url_withheld: bool | Unset = UNSET
    """ Present (true) only on an idempotent replay of the create: the link was shown in the first answer and is not
    repeated. """
    delivery: InvitationDelivery | Unset = UNSET
    """ How the link reaches the person: manual, the link is in this answer for you to pass on. Also when Tubebe
    e-mailed it (email_delivery sent), as your fallback. """
    email_delivery: InvitationEmailDelivery | Unset = UNSET
    """ Whether Tubebe e-mailed the acceptance link to the invited address, from no-reply@tubebe.africa, after the
    invitation was created. Only in the first answer that creates the invitation; an idempotent replay of the create
    has it only when not_configured (the e-mail is never sent twice). """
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

        expires_at = self.expires_at.isoformat()

        invited_by: str = self.invited_by

        created_at = self.created_at.isoformat()

        accepted_at: str | Unset = UNSET
        if not isinstance(self.accepted_at, Unset):
            accepted_at = self.accepted_at.isoformat()

        member_id = self.member_id

        revoked_at: str | Unset = UNSET
        if not isinstance(self.revoked_at, Unset):
            revoked_at = self.revoked_at.isoformat()

        accept_url = self.accept_url

        accept_url_withheld = self.accept_url_withheld

        delivery: str | Unset = UNSET
        if not isinstance(self.delivery, Unset):
            delivery = self.delivery

        email_delivery: dict[str, Any] | Unset = UNSET
        if not isinstance(self.email_delivery, Unset):
            email_delivery = self.email_delivery.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "object": object_,
                "email": email,
                "roles": roles,
                "status": status,
                "expires_at": expires_at,
                "invited_by": invited_by,
                "created_at": created_at,
            }
        )
        if accepted_at is not UNSET:
            field_dict["accepted_at"] = accepted_at
        if member_id is not UNSET:
            field_dict["member_id"] = member_id
        if revoked_at is not UNSET:
            field_dict["revoked_at"] = revoked_at
        if accept_url is not UNSET:
            field_dict["accept_url"] = accept_url
        if accept_url_withheld is not UNSET:
            field_dict["accept_url_withheld"] = accept_url_withheld
        if delivery is not UNSET:
            field_dict["delivery"] = delivery
        if email_delivery is not UNSET:
            field_dict["email_delivery"] = email_delivery

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.invitation_email_delivery import (
            InvitationEmailDelivery,
        )

        d = dict(src_dict)
        id = d.pop("id")

        object_ = cast(Literal["invitation"], d.pop("object"))
        if object_ != "invitation":
            raise ValueError(f"object must match const 'invitation', got '{object_}'")

        email = d.pop("email")

        roles = []
        _roles = d.pop("roles")
        for componentsschemas_roles_item_data in _roles:
            componentsschemas_roles_item = check_role(componentsschemas_roles_item_data)

            roles.append(componentsschemas_roles_item)

        status = check_invitation_status(d.pop("status"))

        expires_at = datetime.datetime.fromisoformat(d.pop("expires_at"))

        invited_by = check_invitation_invited_by(d.pop("invited_by"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        _accepted_at = d.pop("accepted_at", UNSET)
        accepted_at: datetime.datetime | Unset
        if isinstance(_accepted_at, Unset):
            accepted_at = UNSET
        else:
            accepted_at = datetime.datetime.fromisoformat(_accepted_at)

        member_id = d.pop("member_id", UNSET)

        _revoked_at = d.pop("revoked_at", UNSET)
        revoked_at: datetime.datetime | Unset
        if isinstance(_revoked_at, Unset):
            revoked_at = UNSET
        else:
            revoked_at = datetime.datetime.fromisoformat(_revoked_at)

        accept_url = d.pop("accept_url", UNSET)

        accept_url_withheld = d.pop("accept_url_withheld", UNSET)

        _delivery = d.pop("delivery", UNSET)
        delivery: InvitationDelivery | Unset
        if isinstance(_delivery, Unset):
            delivery = UNSET
        else:
            delivery = check_invitation_delivery(_delivery)

        _email_delivery = d.pop("email_delivery", UNSET)
        email_delivery: InvitationEmailDelivery | Unset
        if isinstance(_email_delivery, Unset):
            email_delivery = UNSET
        else:
            email_delivery = InvitationEmailDelivery.from_dict(_email_delivery)

        invitation = cls(
            id=id,
            object_=object_,
            email=email,
            roles=roles,
            status=status,
            expires_at=expires_at,
            invited_by=invited_by,
            created_at=created_at,
            accepted_at=accepted_at,
            member_id=member_id,
            revoked_at=revoked_at,
            accept_url=accept_url,
            accept_url_withheld=accept_url_withheld,
            delivery=delivery,
            email_delivery=email_delivery,
        )

        invitation.additional_properties = d
        return invitation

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
