# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import (
    TYPE_CHECKING,
    Any,
    Literal,
    TypeVar,
    cast,
)

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

if TYPE_CHECKING:
    from ..models.terms_document import TermsDocument


T = TypeVar("T", bound="TermsRequirements")


@_attrs_define
class TermsRequirements:
    object_: Literal["terms_requirements"]
    documents: list[TermsDocument]
    """ The documents a person must accept now; empty while the terms flags are off. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_

        documents = []
        for documents_item_data in self.documents:
            documents_item = documents_item_data.to_dict()
            documents.append(documents_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "documents": documents,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.terms_document import TermsDocument

        d = dict(src_dict)
        object_ = cast(Literal["terms_requirements"], d.pop("object"))
        if object_ != "terms_requirements":
            raise ValueError(
                f"object must match const 'terms_requirements', got '{object_}'"
            )

        documents = []
        _documents = d.pop("documents")
        for documents_item_data in _documents:
            documents_item = TermsDocument.from_dict(documents_item_data)

            documents.append(documents_item)

        terms_requirements = cls(
            object_=object_,
            documents=documents,
        )

        terms_requirements.additional_properties = d
        return terms_requirements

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
