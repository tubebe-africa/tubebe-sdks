# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.terms_acceptance_input_document import (
    TermsAcceptanceInputDocument,
    check_terms_acceptance_input_document,
)
from ..models.terms_acceptance_input_locale import (
    TermsAcceptanceInputLocale,
    check_terms_acceptance_input_locale,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="TermsAcceptanceInput")


@_attrs_define
class TermsAcceptanceInput:
    document: TermsAcceptanceInputDocument
    version: str
    """ The document's current version. """
    text_sha256: str | Unset = UNSET
    """ Optional. The SHA-256 of the text shown; refused (not_current) when it is not the current text's. """
    locale: TermsAcceptanceInputLocale | Unset = "en"
    """ The language of the text shown. """

    def to_dict(self) -> dict[str, Any]:
        document: str = self.document

        version = self.version

        text_sha256 = self.text_sha256

        locale: str | Unset = UNSET
        if not isinstance(self.locale, Unset):
            locale = self.locale

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "document": document,
                "version": version,
            }
        )
        if text_sha256 is not UNSET:
            field_dict["text_sha256"] = text_sha256
        if locale is not UNSET:
            field_dict["locale"] = locale

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        document = check_terms_acceptance_input_document(d.pop("document"))

        version = d.pop("version")

        text_sha256 = d.pop("text_sha256", UNSET)

        _locale = d.pop("locale", UNSET)
        locale: TermsAcceptanceInputLocale | Unset
        if isinstance(_locale, Unset):
            locale = UNSET
        else:
            locale = check_terms_acceptance_input_locale(_locale)

        terms_acceptance_input = cls(
            document=document,
            version=version,
            text_sha256=text_sha256,
            locale=locale,
        )

        return terms_acceptance_input
