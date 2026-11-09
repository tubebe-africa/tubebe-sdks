# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.mapping_template_fields_item_disposition import (
    MappingTemplateFieldsItemDisposition,
    check_mapping_template_fields_item_disposition,
)

T = TypeVar("T", bound="MappingTemplateFieldsItem")


@_attrs_define
class MappingTemplateFieldsItem:
    target: str
    disposition: MappingTemplateFieldsItemDisposition
    """ Clients must tolerate new values. """
    source: None | str
    class_: str
    """ The data class of what it writes (C0 to C4), or empty when not declared. """
    required: bool
    code_list: None | str
    hook: None | str
    reason: None | str
    """ unsupported: why the target cannot carry it. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        target = self.target

        disposition: str = self.disposition

        source: None | str
        source = self.source

        class_ = self.class_

        required = self.required

        code_list: None | str
        code_list = self.code_list

        hook: None | str
        hook = self.hook

        reason: None | str
        reason = self.reason

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "target": target,
                "disposition": disposition,
                "source": source,
                "class": class_,
                "required": required,
                "code_list": code_list,
                "hook": hook,
                "reason": reason,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        target = d.pop("target")

        disposition = check_mapping_template_fields_item_disposition(
            d.pop("disposition")
        )

        def _parse_source(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        source = _parse_source(d.pop("source"))

        class_ = d.pop("class")

        required = d.pop("required")

        def _parse_code_list(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        code_list = _parse_code_list(d.pop("code_list"))

        def _parse_hook(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        hook = _parse_hook(d.pop("hook"))

        def _parse_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        reason = _parse_reason(d.pop("reason"))

        mapping_template_fields_item = cls(
            target=target,
            disposition=disposition,
            source=source,
            class_=class_,
            required=required,
            code_list=code_list,
            hook=hook,
            reason=reason,
        )

        mapping_template_fields_item.additional_properties = d
        return mapping_template_fields_item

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
