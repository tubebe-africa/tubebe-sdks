# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

if TYPE_CHECKING:
    from ..models.rfi_option import RfiOption


T = TypeVar("T", bound="RfiFeatureQuestion")


@_attrs_define
class RfiFeatureQuestion:
    field: str
    label: str
    help_: str
    options: list[RfiOption]
    """ yes, maybe, no. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        field = self.field

        label = self.label

        help_ = self.help_

        options = []
        for options_item_data in self.options:
            options_item = options_item_data.to_dict()
            options.append(options_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "field": field,
                "label": label,
                "help": help_,
                "options": options,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.rfi_option import RfiOption

        d = dict(src_dict)
        field = d.pop("field")

        label = d.pop("label")

        help_ = d.pop("help")

        options = []
        _options = d.pop("options")
        for options_item_data in _options:
            options_item = RfiOption.from_dict(options_item_data)

            options.append(options_item)

        rfi_feature_question = cls(
            field=field,
            label=label,
            help_=help_,
            options=options,
        )

        rfi_feature_question.additional_properties = d
        return rfi_feature_question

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
