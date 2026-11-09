# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="MappingTemplateCertification")


@_attrs_define
class MappingTemplateCertification:
    document: str
    certifiable: bool
    missing: list[str]
    """ Compliance-critical fields it does not carry. """
    review: list[str]
    note: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        document = self.document

        certifiable = self.certifiable

        missing = self.missing

        review = self.review

        note = self.note

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "document": document,
                "certifiable": certifiable,
                "missing": missing,
                "review": review,
            }
        )
        if note is not UNSET:
            field_dict["note"] = note

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        document = d.pop("document")

        certifiable = d.pop("certifiable")

        missing = cast(list[str], d.pop("missing"))

        review = cast(list[str], d.pop("review"))

        note = d.pop("note", UNSET)

        mapping_template_certification = cls(
            document=document,
            certifiable=certifiable,
            missing=missing,
            review=review,
            note=note,
        )

        mapping_template_certification.additional_properties = d
        return mapping_template_certification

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
