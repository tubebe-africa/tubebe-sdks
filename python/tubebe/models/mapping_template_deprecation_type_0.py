# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

T = TypeVar("T", bound="MappingTemplateDeprecationType0")


@_attrs_define
class MappingTemplateDeprecationType0:
    deprecated_on: datetime.date
    expires_on: datetime.date
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        deprecated_on = self.deprecated_on.isoformat()

        expires_on = self.expires_on.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "deprecated_on": deprecated_on,
                "expires_on": expires_on,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        deprecated_on = datetime.date.fromisoformat(d.pop("deprecated_on"))

        expires_on = datetime.date.fromisoformat(d.pop("expires_on"))

        mapping_template_deprecation_type_0 = cls(
            deprecated_on=deprecated_on,
            expires_on=expires_on,
        )

        mapping_template_deprecation_type_0.additional_properties = d
        return mapping_template_deprecation_type_0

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
