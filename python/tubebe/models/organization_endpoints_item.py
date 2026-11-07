# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.organization_endpoints_item_scheme import (
    OrganizationEndpointsItemScheme,
    check_organization_endpoints_item_scheme,
)

T = TypeVar("T", bound="OrganizationEndpointsItem")


@_attrs_define
class OrganizationEndpointsItem:
    scheme: OrganizationEndpointsItemScheme
    id: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        scheme: str = self.scheme

        id = self.id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "scheme": scheme,
                "id": id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        scheme = check_organization_endpoints_item_scheme(d.pop("scheme"))

        id = d.pop("id")

        organization_endpoints_item = cls(
            scheme=scheme,
            id=id,
        )

        organization_endpoints_item.additional_properties = d
        return organization_endpoints_item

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
