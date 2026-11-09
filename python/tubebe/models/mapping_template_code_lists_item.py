# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

if TYPE_CHECKING:
    from ..models.mapping_template_code_lists_item_entries import (
        MappingTemplateCodeListsItemEntries,
    )


T = TypeVar("T", bound="MappingTemplateCodeListsItem")


@_attrs_define
class MappingTemplateCodeListsItem:
    name: str
    description: str
    overridable: bool
    """ A partner profile may replace its entries. """
    entries: MappingTemplateCodeListsItemEntries
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        description = self.description

        overridable = self.overridable

        entries = self.entries.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "description": description,
                "overridable": overridable,
                "entries": entries,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.mapping_template_code_lists_item_entries import (
            MappingTemplateCodeListsItemEntries,
        )

        d = dict(src_dict)
        name = d.pop("name")

        description = d.pop("description")

        overridable = d.pop("overridable")

        entries = MappingTemplateCodeListsItemEntries.from_dict(d.pop("entries"))

        mapping_template_code_lists_item = cls(
            name=name,
            description=description,
            overridable=overridable,
            entries=entries,
        )

        mapping_template_code_lists_item.additional_properties = d
        return mapping_template_code_lists_item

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
