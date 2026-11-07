# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.custom_field_definition_create_object import (
    CustomFieldDefinitionCreateObject,
    check_custom_field_definition_create_object,
)
from ..models.custom_field_definition_create_type import (
    CustomFieldDefinitionCreateType,
    check_custom_field_definition_create_type,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="CustomFieldDefinitionCreate")


@_attrs_define
class CustomFieldDefinitionCreate:
    object_: CustomFieldDefinitionCreateObject
    key: str
    type_: CustomFieldDefinitionCreateType
    enum_options: list[str] | Unset = UNSET
    max_length: int | Unset = UNSET
    required: bool | Unset = False

    def to_dict(self) -> dict[str, Any]:
        object_: str = self.object_

        key = self.key

        type_: str = self.type_

        enum_options: list[str] | Unset = UNSET
        if not isinstance(self.enum_options, Unset):
            enum_options = self.enum_options

        max_length = self.max_length

        required = self.required

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "object": object_,
                "key": key,
                "type": type_,
            }
        )
        if enum_options is not UNSET:
            field_dict["enum_options"] = enum_options
        if max_length is not UNSET:
            field_dict["max_length"] = max_length
        if required is not UNSET:
            field_dict["required"] = required

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        object_ = check_custom_field_definition_create_object(d.pop("object"))

        key = d.pop("key")

        type_ = check_custom_field_definition_create_type(d.pop("type"))

        enum_options = cast(list[str], d.pop("enum_options", UNSET))

        max_length = d.pop("max_length", UNSET)

        required = d.pop("required", UNSET)

        custom_field_definition_create = cls(
            object_=object_,
            key=key,
            type_=type_,
            enum_options=enum_options,
            max_length=max_length,
            required=required,
        )

        return custom_field_definition_create
