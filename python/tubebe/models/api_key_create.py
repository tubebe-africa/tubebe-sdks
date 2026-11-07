# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.api_key_role import ApiKeyRole, check_api_key_role

T = TypeVar("T", bound="ApiKeyCreate")


@_attrs_define
class ApiKeyCreate:
    name: str
    """ Your name for it: the system that will use it. """
    role: ApiKeyRole
    """ The Workspace role whose work the key does (people.yaml Role): orders, finance, dispatch or viewer. Never
    admin: a key never manages people, keys, webhooks or usage. """

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        role: str = self.role

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
                "role": role,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        name = d.pop("name")

        role = check_api_key_role(d.pop("role"))

        api_key_create = cls(
            name=name,
            role=role,
        )

        return api_key_create
