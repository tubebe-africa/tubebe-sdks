# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.unit_content import UnitContent


T = TypeVar("T", bound="HandlingUnit")


@_attrs_define
class HandlingUnit:
    sscc: str
    contents: list[UnitContent]
    package_unit: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        sscc = self.sscc

        contents = []
        for contents_item_data in self.contents:
            contents_item = contents_item_data.to_dict()
            contents.append(contents_item)

        package_unit = self.package_unit

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "sscc": sscc,
                "contents": contents,
            }
        )
        if package_unit is not UNSET:
            field_dict["package_unit"] = package_unit

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.unit_content import UnitContent

        d = dict(src_dict)
        sscc = d.pop("sscc")

        contents = []
        _contents = d.pop("contents")
        for contents_item_data in _contents:
            contents_item = UnitContent.from_dict(contents_item_data)

            contents.append(contents_item)

        package_unit = d.pop("package_unit", UNSET)

        handling_unit = cls(
            sscc=sscc,
            contents=contents,
            package_unit=package_unit,
        )

        handling_unit.additional_properties = d
        return handling_unit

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
