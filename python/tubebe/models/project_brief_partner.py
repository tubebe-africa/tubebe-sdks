# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

T = TypeVar("T", bound="ProjectBriefPartner")


@_attrs_define
class ProjectBriefPartner:
    listing_id: str
    listing_name: str
    legal_name: str

    def to_dict(self) -> dict[str, Any]:
        listing_id = self.listing_id

        listing_name = self.listing_name

        legal_name = self.legal_name

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "listing_id": listing_id,
                "listing_name": listing_name,
                "legal_name": legal_name,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        listing_id = d.pop("listing_id")

        listing_name = d.pop("listing_name")

        legal_name = d.pop("legal_name")

        project_brief_partner = cls(
            listing_id=listing_id,
            listing_name=listing_name,
            legal_name=legal_name,
        )

        return project_brief_partner
