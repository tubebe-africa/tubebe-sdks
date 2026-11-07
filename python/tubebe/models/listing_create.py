# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.listing_type import ListingType, check_listing_type
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.listing_content import ListingContent


T = TypeVar("T", bound="ListingCreate")


@_attrs_define
class ListingCreate:
    type_: ListingType
    """ The kind of listing. Which types an organisation may create follows its partner roles. """
    content: ListingContent | Unset = UNSET
    """ The reviewable content of a revision. Optional while a draft; submitting needs slug, name, summary,
    description, countries_served, industries, pricing and support_url. Immutable from submit (content_digest). """

    def to_dict(self) -> dict[str, Any]:
        type_: str = self.type_

        content: dict[str, Any] | Unset = UNSET
        if not isinstance(self.content, Unset):
            content = self.content.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "type": type_,
            }
        )
        if content is not UNSET:
            field_dict["content"] = content

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.listing_content import ListingContent

        d = dict(src_dict)
        type_ = check_listing_type(d.pop("type"))

        _content = d.pop("content", UNSET)
        content: ListingContent | Unset
        if isinstance(_content, Unset):
            content = UNSET
        else:
            content = ListingContent.from_dict(_content)

        listing_create = cls(
            type_=type_,
            content=content,
        )

        return listing_create
