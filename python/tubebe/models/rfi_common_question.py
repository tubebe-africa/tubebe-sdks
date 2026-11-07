# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.rfi_common_question_kind import (
    RfiCommonQuestionKind,
    check_rfi_common_question_kind,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.rfi_option import RfiOption


T = TypeVar("T", bound="RfiCommonQuestion")


@_attrs_define
class RfiCommonQuestion:
    field: str
    """ join_reference, etims_registered, payment_preference, other_roles or notes. """
    question: str
    kind: RfiCommonQuestionKind
    """ reference: read-only (the Join request); choice: one option; roles: several other roles; text: plain text.
    """
    required: bool | Unset = UNSET
    """ Needed to submit. """
    read_only: bool | Unset = UNSET
    max_length: int | Unset = UNSET
    options: list[RfiOption] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        field = self.field

        question = self.question

        kind: str = self.kind

        required = self.required

        read_only = self.read_only

        max_length = self.max_length

        options: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.options, Unset):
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
                "kind": kind,
            }
        )
        if required is not UNSET:
            field_dict["required"] = required
        if read_only is not UNSET:
            field_dict["read_only"] = read_only
        if max_length is not UNSET:
            field_dict["max_length"] = max_length
        if options is not UNSET:
            field_dict["options"] = options

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.rfi_option import RfiOption

        d = dict(src_dict)
        field = d.pop("field")

        question = d.pop("question")

        kind = check_rfi_common_question_kind(d.pop("kind"))

        required = d.pop("required", UNSET)

        read_only = d.pop("read_only", UNSET)

        max_length = d.pop("max_length", UNSET)

        _options = d.pop("options", UNSET)
        options: list[RfiOption] | Unset = UNSET
        if _options is not UNSET:
            options = []
            for options_item_data in _options:
                options_item = RfiOption.from_dict(options_item_data)

                options.append(options_item)

        rfi_common_question = cls(
            field=field,
            question=question,
            kind=kind,
            required=required,
            read_only=read_only,
            max_length=max_length,
            options=options,
        )

        rfi_common_question.additional_properties = d
        return rfi_common_question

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
