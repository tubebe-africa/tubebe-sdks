# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.connector_support_implementation import (
    ConnectorSupportImplementation,
    check_connector_support_implementation,
)

T = TypeVar("T", bound="ConnectorSupport")


@_attrs_define
class ConnectorSupport:
    maintainer: str
    boundary: str
    """ What the publisher supports and what stays with the business or its implementation partner. """
    implementation: ConnectorSupportImplementation
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        maintainer = self.maintainer

        boundary = self.boundary

        implementation: str = self.implementation

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "maintainer": maintainer,
                "boundary": boundary,
                "implementation": implementation,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        maintainer = d.pop("maintainer")

        boundary = d.pop("boundary")

        implementation = check_connector_support_implementation(d.pop("implementation"))

        connector_support = cls(
            maintainer=maintainer,
            boundary=boundary,
            implementation=implementation,
        )

        connector_support.additional_properties = d
        return connector_support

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
