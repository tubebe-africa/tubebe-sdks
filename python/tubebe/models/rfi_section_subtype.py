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
    from ..models.rfi_option import RfiOption


T = TypeVar("T", bound="RfiSectionSubtype")


@_attrs_define
class RfiSectionSubtype:
    field: Literal["subtype"]
    question: str
    required: bool
    options: list[RfiOption]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        field = self.field

        question = self.question

        required = self.required

        options = []
        for options_item_data in self.options:
            options_item = options_item_data.to_dict()
            options.append(options_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "field": field,
                "question": question,
                "required": required,
                "options": options,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.rfi_option import RfiOption

        d = dict(src_dict)
        field = cast(Literal["subtype"], d.pop("field"))
        if field != "subtype":
            raise ValueError(f"field must match const 'subtype', got '{field}'")

        question = d.pop("question")

        required = d.pop("required")

        options = []
        _options = d.pop("options")
        for options_item_data in _options:
            options_item = RfiOption.from_dict(options_item_data)

            options.append(options_item)

        rfi_section_subtype = cls(
            field=field,
            question=question,
            required=required,
            options=options,
        )

        rfi_section_subtype.additional_properties = d
        return rfi_section_subtype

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
