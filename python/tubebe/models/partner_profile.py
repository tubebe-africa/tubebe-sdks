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
from typing_extensions import Self

from ..models.listing_type import ListingType, check_listing_type
from ..models.partner_profile_status import (
    PartnerProfileStatus,
    check_partner_profile_status,
)
from ..models.partner_role import PartnerRole, check_partner_role

T = TypeVar("T", bound="PartnerProfile")


@_attrs_define
class PartnerProfile:
    """Your organisation's partner profile, created by Tubebe after your application is accepted. Never the recorded
    authority.

    """

    object_: Literal["partner_profile"]
    organization_id: str
    roles: list[PartnerRole]
    status: PartnerProfileStatus
    listing_types_allowed: list[ListingType]
    version: int
    created_at: datetime.datetime

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_

        organization_id = self.organization_id

        roles = []
        for roles_item_data in self.roles:
            roles_item: str = roles_item_data
            roles.append(roles_item)

        status: str = self.status

        listing_types_allowed = []
        for listing_types_allowed_item_data in self.listing_types_allowed:
            listing_types_allowed_item: str = listing_types_allowed_item_data
            listing_types_allowed.append(listing_types_allowed_item)

        version = self.version

        created_at = self.created_at.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "object": object_,
                "organization_id": organization_id,
                "roles": roles,
                "status": status,
                "listing_types_allowed": listing_types_allowed,
                "version": version,
                "created_at": created_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        object_ = cast(Literal["partner_profile"], d.pop("object"))
        if object_ != "partner_profile":
            raise ValueError(
                f"object must match const 'partner_profile', got '{object_}'"
            )

        organization_id = d.pop("organization_id")

        roles = []
        _roles = d.pop("roles")
        for roles_item_data in _roles:
            roles_item = check_partner_role(roles_item_data)

            roles.append(roles_item)

        status = check_partner_profile_status(d.pop("status"))

        listing_types_allowed = []
        _listing_types_allowed = d.pop("listing_types_allowed")
        for listing_types_allowed_item_data in _listing_types_allowed:
            listing_types_allowed_item = check_listing_type(
                listing_types_allowed_item_data
            )

            listing_types_allowed.append(listing_types_allowed_item)

        version = d.pop("version")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        partner_profile = cls(
            object_=object_,
            organization_id=organization_id,
            roles=roles,
            status=status,
            listing_types_allowed=listing_types_allowed,
            version=version,
            created_at=created_at,
        )

        return partner_profile
