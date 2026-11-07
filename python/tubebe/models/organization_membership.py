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

from ..models.organization_membership_verification_status import (
    OrganizationMembershipVerificationStatus,
    check_organization_membership_verification_status,
)
from ..models.role import Role, check_role

T = TypeVar("T", bound="OrganizationMembership")


@_attrs_define
class OrganizationMembership:
    """One organisation the signed-in person is an active member of, with their roles there (DS-225). Each organisation
    gives its own roles: what the person may do in one never carries to another.

    """

    object_: Literal["organization_membership"]
    organization_id: str
    legal_name: str
    trading_name: None | str
    verification_status: OrganizationMembershipVerificationStatus
    member_id: str
    roles: list[Role]
    joined_at: datetime.datetime
    home: bool
    """ The organisation the token names (tubebe_org): calls without X-Tubebe-Organization act for it. """
    current: bool
    """ The organisation this call acted for. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_

        organization_id = self.organization_id

        legal_name = self.legal_name

        trading_name: None | str
        trading_name = self.trading_name

        verification_status: str = self.verification_status

        member_id = self.member_id

        roles = []
        for componentsschemas_roles_item_data in self.roles:
            componentsschemas_roles_item: str = componentsschemas_roles_item_data
            roles.append(componentsschemas_roles_item)

        joined_at = self.joined_at.isoformat()

        home = self.home

        current = self.current

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "organization_id": organization_id,
                "legal_name": legal_name,
                "trading_name": trading_name,
                "verification_status": verification_status,
                "member_id": member_id,
                "roles": roles,
                "joined_at": joined_at,
                "home": home,
                "current": current,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        object_ = cast(Literal["organization_membership"], d.pop("object"))
        if object_ != "organization_membership":
            raise ValueError(
                f"object must match const 'organization_membership', got '{object_}'"
            )

        organization_id = d.pop("organization_id")

        legal_name = d.pop("legal_name")

        def _parse_trading_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        trading_name = _parse_trading_name(d.pop("trading_name"))

        verification_status = check_organization_membership_verification_status(
            d.pop("verification_status")
        )

        member_id = d.pop("member_id")

        roles = []
        _roles = d.pop("roles")
        for componentsschemas_roles_item_data in _roles:
            componentsschemas_roles_item = check_role(componentsschemas_roles_item_data)

            roles.append(componentsschemas_roles_item)

        joined_at = datetime.datetime.fromisoformat(d.pop("joined_at"))

        home = d.pop("home")

        current = d.pop("current")

        organization_membership = cls(
            object_=object_,
            organization_id=organization_id,
            legal_name=legal_name,
            trading_name=trading_name,
            verification_status=verification_status,
            member_id=member_id,
            roles=roles,
            joined_at=joined_at,
            home=home,
            current=current,
        )

        organization_membership.additional_properties = d
        return organization_membership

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
