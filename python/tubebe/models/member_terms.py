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


T = TypeVar("T", bound="MemberTerms")


@_attrs_define
class MemberTerms:
    object_: Literal["member_terms"]
    required: list[TermsDocument]
    pending: list[TermsDocument]
    """ The required documents you have not accepted at their current version in this organisation: the apps ask
    before going on. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_

        required = []
        for required_item_data in self.required:
            required_item = required_item_data.to_dict()
            required.append(required_item)

        pending = []
        for pending_item_data in self.pending:
            pending_item = pending_item_data.to_dict()
            pending.append(pending_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "required": required,
                "pending": pending,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.terms_document import TermsDocument

        d = dict(src_dict)
        object_ = cast(Literal["member_terms"], d.pop("object"))
        if object_ != "member_terms":
            raise ValueError(f"object must match const 'member_terms', got '{object_}'")

        required = []
        _required = d.pop("required")
        for required_item_data in _required:
            required_item = TermsDocument.from_dict(required_item_data)

            required.append(required_item)

        pending = []
        _pending = d.pop("pending")
        for pending_item_data in _pending:
            pending_item = TermsDocument.from_dict(pending_item_data)

            pending.append(pending_item)

        member_terms = cls(
            object_=object_,
            required=required,
            pending=pending,
        )

        member_terms.additional_properties = d
        return member_terms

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
