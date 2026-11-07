# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import (
    TYPE_CHECKING,
    Any,
    Literal,
    TypeVar,
    cast,
)

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

if TYPE_CHECKING:
    from ..models.error_dictionary_entry import ErrorDictionaryEntry
    from ..models.error_dictionary_error_sources_item import (
        ErrorDictionaryErrorSourcesItem,
    )


T = TypeVar("T", bound="ErrorDictionary")


@_attrs_define
class ErrorDictionary:
    """The error dictionary (GET /errors)."""

    object_: Literal["error_dictionary"]
    error_sources: list[ErrorDictionaryErrorSourcesItem]
    """ The values of `error_source` and what each means. """
    data: list[ErrorDictionaryEntry]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_

        error_sources = []
        for error_sources_item_data in self.error_sources:
            error_sources_item = error_sources_item_data.to_dict()
            error_sources.append(error_sources_item)

        data = []
        for data_item_data in self.data:
            data_item = data_item_data.to_dict()
            data.append(data_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "error_sources": error_sources,
                "data": data,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.error_dictionary_entry import (
            ErrorDictionaryEntry,
        )
        from ..models.error_dictionary_error_sources_item import (
            ErrorDictionaryErrorSourcesItem,
        )

        d = dict(src_dict)
        object_ = cast(Literal["error_dictionary"], d.pop("object"))
        if object_ != "error_dictionary":
            raise ValueError(
                f"object must match const 'error_dictionary', got '{object_}'"
            )

        error_sources = []
        _error_sources = d.pop("error_sources")
        for error_sources_item_data in _error_sources:
            error_sources_item = ErrorDictionaryErrorSourcesItem.from_dict(
                error_sources_item_data
            )

            error_sources.append(error_sources_item)

        data = []
        _data = d.pop("data")
        for data_item_data in _data:
            data_item = ErrorDictionaryEntry.from_dict(data_item_data)

            data.append(data_item)

        error_dictionary = cls(
            object_=object_,
            error_sources=error_sources,
            data=data,
        )

        error_dictionary.additional_properties = d
        return error_dictionary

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
