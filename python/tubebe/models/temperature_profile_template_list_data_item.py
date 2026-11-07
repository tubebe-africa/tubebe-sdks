# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="TemperatureProfileTemplateListDataItem")


@_attrs_define
class TemperatureProfileTemplateListDataItem:
    key: str | Unset = UNSET
    name: str | Unset = UNSET
    min_celsius: str | Unset = UNSET
    max_celsius: str | Unset = UNSET
    note: str | Unset = UNSET
    source_citation: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        key = self.key

        name = self.name

        min_celsius = self.min_celsius

        max_celsius = self.max_celsius

        note = self.note

        source_citation = self.source_citation

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if key is not UNSET:
            field_dict["key"] = key
        if name is not UNSET:
            field_dict["name"] = name
        if min_celsius is not UNSET:
            field_dict["min_celsius"] = min_celsius
        if max_celsius is not UNSET:
            field_dict["max_celsius"] = max_celsius
        if note is not UNSET:
            field_dict["note"] = note
        if source_citation is not UNSET:
            field_dict["source_citation"] = source_citation

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        key = d.pop("key", UNSET)

        name = d.pop("name", UNSET)

        min_celsius = d.pop("min_celsius", UNSET)

        max_celsius = d.pop("max_celsius", UNSET)

        note = d.pop("note", UNSET)

        source_citation = d.pop("source_citation", UNSET)

        temperature_profile_template_list_data_item = cls(
            key=key,
            name=name,
            min_celsius=min_celsius,
            max_celsius=max_celsius,
            note=note,
            source_citation=source_citation,
        )

        temperature_profile_template_list_data_item.additional_properties = d
        return temperature_profile_template_list_data_item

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
