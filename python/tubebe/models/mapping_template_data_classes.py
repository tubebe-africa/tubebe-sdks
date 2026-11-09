# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="MappingTemplateDataClasses")


@_attrs_define
class MappingTemplateDataClasses:
    highest: str
    """ The highest data class it can write. """
    personal: list[str]
    """ Targets of personal data (C3 or C4). """
    legal_basis: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        highest = self.highest

        personal = self.personal

        legal_basis = self.legal_basis

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "highest": highest,
                "personal": personal,
            }
        )
        if legal_basis is not UNSET:
            field_dict["legal_basis"] = legal_basis

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        highest = d.pop("highest")

        personal = cast(list[str], d.pop("personal"))

        legal_basis = d.pop("legal_basis", UNSET)

        mapping_template_data_classes = cls(
            highest=highest,
            personal=personal,
            legal_basis=legal_basis,
        )

        mapping_template_data_classes.additional_properties = d
        return mapping_template_data_classes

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
