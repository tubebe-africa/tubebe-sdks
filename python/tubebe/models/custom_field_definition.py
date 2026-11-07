# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.custom_field_definition_object import (
    CustomFieldDefinitionObject,
    check_custom_field_definition_object,
)
from ..models.custom_field_definition_type import (
    CustomFieldDefinitionType,
    check_custom_field_definition_type,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="CustomFieldDefinition")


@_attrs_define
class CustomFieldDefinition:
    """A custom field your organisation defines for one object kind. Objects accept only defined keys, each typed (API
    Style Guide, custom fields).

    """

    id: str
    object_: CustomFieldDefinitionObject
    key: str
    type_: CustomFieldDefinitionType
    required: bool
    """ A required field must have a value on every new object of its kind. """
    created_at: datetime.datetime
    enum_options: list[str] | Unset = UNSET
    """ Allowed values; enum fields only. """
    max_length: int | Unset = UNSET
    """ Text fields only; default 500. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        object_: str = self.object_

        key = self.key

        type_: str = self.type_

        required = self.required

        created_at = self.created_at.isoformat()

        enum_options: list[str] | Unset = UNSET
        if not isinstance(self.enum_options, Unset):
            enum_options = self.enum_options

        max_length = self.max_length

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "object": object_,
                "key": key,
                "type": type_,
                "required": required,
                "created_at": created_at,
            }
        )
        if enum_options is not UNSET:
            field_dict["enum_options"] = enum_options
        if max_length is not UNSET:
            field_dict["max_length"] = max_length

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        object_ = check_custom_field_definition_object(d.pop("object"))

        key = d.pop("key")

        type_ = check_custom_field_definition_type(d.pop("type"))

        required = d.pop("required")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        enum_options = cast(list[str], d.pop("enum_options", UNSET))

        max_length = d.pop("max_length", UNSET)

        custom_field_definition = cls(
            id=id,
            object_=object_,
            key=key,
            type_=type_,
            required=required,
            created_at=created_at,
            enum_options=enum_options,
            max_length=max_length,
        )

        custom_field_definition.additional_properties = d
        return custom_field_definition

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
