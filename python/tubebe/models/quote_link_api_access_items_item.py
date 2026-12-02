# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.quote_link_api_access_items_item_key import (
    QuoteLinkAPIAccessItemsItemKey,
    check_quote_link_api_access_items_item_key,
)

T = TypeVar("T", bound="QuoteLinkAPIAccessItemsItem")


@_attrs_define
class QuoteLinkAPIAccessItemsItem:
    key: QuoteLinkAPIAccessItemsItemKey
    title: str
    text: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        key: str = self.key

        title = self.title

        text = self.text

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "key": key,
                "title": title,
                "text": text,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        key = check_quote_link_api_access_items_item_key(d.pop("key"))

        title = d.pop("title")

        text = d.pop("text")

        quote_link_api_access_items_item = cls(
            key=key,
            title=title,
            text=text,
        )

        quote_link_api_access_items_item.additional_properties = d
        return quote_link_api_access_items_item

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
