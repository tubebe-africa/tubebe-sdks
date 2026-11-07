# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

T = TypeVar("T", bound="ListingPublish")


@_attrs_define
class ListingPublish:
    revision_id: str
    """ An approved revision of this listing. """

    def to_dict(self) -> dict[str, Any]:
        revision_id = self.revision_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "revision_id": revision_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        revision_id = d.pop("revision_id")

        listing_publish = cls(
            revision_id=revision_id,
        )

        return listing_publish
