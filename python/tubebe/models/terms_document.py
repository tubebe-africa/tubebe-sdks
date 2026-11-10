# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.terms_document_document import (
    TermsDocumentDocument,
    check_terms_document_document,
)
from ..models.terms_document_kind import TermsDocumentKind, check_terms_document_kind
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.terms_text import TermsText


T = TypeVar("T", bound="TermsDocument")


@_attrs_define
class TermsDocument:
    document: TermsDocumentDocument
    version: str
    title: str
    kind: TermsDocumentKind
    """ accept: agreed to (the User Terms, the Acceptable Use Policy); acknowledge: read (the privacy notice). """
    texts: list[TermsText]
    path: str | Unset = UNSET
    """ Where the apps show the document (the privacy notice: /privacy?version=...). """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        document: str = self.document

        version = self.version

        title = self.title

        kind: str = self.kind

        texts = []
        for texts_item_data in self.texts:
            texts_item = texts_item_data.to_dict()
            texts.append(texts_item)

        path = self.path

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "document": document,
                "version": version,
                "title": title,
                "kind": kind,
                "texts": texts,
            }
        )
        if path is not UNSET:
            field_dict["path"] = path

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.terms_text import TermsText

        d = dict(src_dict)
        document = check_terms_document_document(d.pop("document"))

        version = d.pop("version")

        title = d.pop("title")

        kind = check_terms_document_kind(d.pop("kind"))

        texts = []
        _texts = d.pop("texts")
        for texts_item_data in _texts:
            texts_item = TermsText.from_dict(texts_item_data)

            texts.append(texts_item)

        path = d.pop("path", UNSET)

        terms_document = cls(
            document=document,
            version=version,
            title=title,
            kind=kind,
            texts=texts,
            path=path,
        )

        terms_document.additional_properties = d
        return terms_document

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
