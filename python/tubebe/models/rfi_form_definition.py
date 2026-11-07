# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

if TYPE_CHECKING:
    from ..models.rfi_common_question import RfiCommonQuestion
    from ..models.rfi_section import RfiSection


T = TypeVar("T", bound="RfiFormDefinition")


@_attrs_define
class RfiFormDefinition:
    spec_version: str
    common: list[RfiCommonQuestion]
    sections: list[RfiSection]
    """ One per role asked, in the spec's order. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        spec_version = self.spec_version

        common = []
        for common_item_data in self.common:
            common_item = common_item_data.to_dict()
            common.append(common_item)

        sections = []
        for sections_item_data in self.sections:
            sections_item = sections_item_data.to_dict()
            sections.append(sections_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "spec_version": spec_version,
                "common": common,
                "sections": sections,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.rfi_common_question import RfiCommonQuestion
        from ..models.rfi_section import RfiSection

        d = dict(src_dict)
        spec_version = d.pop("spec_version")

        common = []
        _common = d.pop("common")
        for common_item_data in _common:
            common_item = RfiCommonQuestion.from_dict(common_item_data)

            common.append(common_item)

        sections = []
        _sections = d.pop("sections")
        for sections_item_data in _sections:
            sections_item = RfiSection.from_dict(sections_item_data)

            sections.append(sections_item)

        rfi_form_definition = cls(
            spec_version=spec_version,
            common=common,
            sections=sections,
        )

        rfi_form_definition.additional_properties = d
        return rfi_form_definition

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
