# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.package import Package, check_package
from ..models.purpose import Purpose, check_purpose

T = TypeVar("T", bound="EligibleGranteePurposesItem")


@_attrs_define
class EligibleGranteePurposesItem:
    purpose: Purpose
    scopes: list[Package]

    def to_dict(self) -> dict[str, Any]:
        purpose: str = self.purpose

        scopes = []
        for scopes_item_data in self.scopes:
            scopes_item: str = scopes_item_data
            scopes.append(scopes_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "purpose": purpose,
                "scopes": scopes,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        purpose = check_purpose(d.pop("purpose"))

        scopes = []
        _scopes = d.pop("scopes")
        for scopes_item_data in _scopes:
            scopes_item = check_package(scopes_item_data)

            scopes.append(scopes_item)

        eligible_grantee_purposes_item = cls(
            purpose=purpose,
            scopes=scopes,
        )

        return eligible_grantee_purposes_item
