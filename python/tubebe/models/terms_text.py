# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.terms_text_locale import TermsTextLocale, check_terms_text_locale
from ..types import UNSET, Unset

T = TypeVar("T", bound="TermsText")


@_attrs_define
class TermsText:
    locale: TermsTextLocale
    text_sha256: str
    """ The SHA-256 of this text; an acceptance records it. """
    text: str | Unset = UNSET
    """ The document's text (one paragraph per line); absent for the privacy notice, which the apps show at path.
    """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        locale: str = self.locale

        text_sha256 = self.text_sha256

        text = self.text

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "locale": locale,
                "text_sha256": text_sha256,
            }
        )
        if text is not UNSET:
            field_dict["text"] = text

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        locale = check_terms_text_locale(d.pop("locale"))

        text_sha256 = d.pop("text_sha256")

        text = d.pop("text", UNSET)

        terms_text = cls(
            locale=locale,
            text_sha256=text_sha256,
            text=text,
        )

        terms_text.additional_properties = d
        return terms_text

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
