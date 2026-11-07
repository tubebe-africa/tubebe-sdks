# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.error_dictionary_error_sources_item_value import (
    ErrorDictionaryErrorSourcesItemValue,
    check_error_dictionary_error_sources_item_value,
)

T = TypeVar("T", bound="ErrorDictionaryErrorSourcesItem")


@_attrs_define
class ErrorDictionaryErrorSourcesItem:
    value: ErrorDictionaryErrorSourcesItemValue
    meaning: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        value: str = self.value

        meaning = self.meaning

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "value": value,
                "meaning": meaning,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        value = check_error_dictionary_error_sources_item_value(d.pop("value"))

        meaning = d.pop("meaning")

        error_dictionary_error_sources_item = cls(
            value=value,
            meaning=meaning,
        )

        error_dictionary_error_sources_item.additional_properties = d
        return error_dictionary_error_sources_item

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
