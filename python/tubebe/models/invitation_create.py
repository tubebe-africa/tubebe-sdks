# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.role import Role, check_role

T = TypeVar("T", bound="InvitationCreate")


@_attrs_define
class InvitationCreate:
    email: str
    roles: list[Role]

    def to_dict(self) -> dict[str, Any]:
        email = self.email

        roles = []
        for componentsschemas_roles_item_data in self.roles:
            componentsschemas_roles_item: str = componentsschemas_roles_item_data
            roles.append(componentsschemas_roles_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "email": email,
                "roles": roles,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        email = d.pop("email")

        roles = []
        _roles = d.pop("roles")
        for componentsschemas_roles_item_data in _roles:
            componentsschemas_roles_item = check_role(componentsschemas_roles_item_data)

            roles.append(componentsschemas_roles_item)

        invitation_create = cls(
            email=email,
            roles=roles,
        )

        return invitation_create
