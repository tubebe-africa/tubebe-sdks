# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.error_dictionary_entry_error_source import (
    ErrorDictionaryEntryErrorSource,
    check_error_dictionary_entry_error_source,
)

T = TypeVar("T", bound="ErrorDictionaryEntry")


@_attrs_define
class ErrorDictionaryEntry:
    """One problem code."""

    code: str
    title: str
    statuses: list[int]
    """ The HTTP statuses the code is returned with; empty when it carries the status of the step it reports. """
    error_source: ErrorDictionaryEntryErrorSource
    """ The default; one problem may name another. """
    suggested_action: str
    doc_url: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        code = self.code

        title = self.title

        statuses = self.statuses

        error_source: str = self.error_source

        suggested_action = self.suggested_action

        doc_url = self.doc_url

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "code": code,
                "title": title,
                "statuses": statuses,
                "error_source": error_source,
                "suggested_action": suggested_action,
                "doc_url": doc_url,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        code = d.pop("code")

        title = d.pop("title")

        statuses = cast(list[int], d.pop("statuses"))

        error_source = check_error_dictionary_entry_error_source(d.pop("error_source"))

        suggested_action = d.pop("suggested_action")

        doc_url = d.pop("doc_url")

        error_dictionary_entry = cls(
            code=code,
            title=title,
            statuses=statuses,
            error_source=error_source,
            suggested_action=suggested_action,
            doc_url=doc_url,
        )

        error_dictionary_entry.additional_properties = d
        return error_dictionary_entry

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
