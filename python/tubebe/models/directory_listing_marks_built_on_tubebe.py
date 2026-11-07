# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

T = TypeVar("T", bound="DirectoryListingMarksBuiltOnTubebe")


@_attrs_define
class DirectoryListingMarksBuiltOnTubebe:
    certificate_id: str
    href: str

    def to_dict(self) -> dict[str, Any]:
        certificate_id = self.certificate_id

        href = self.href

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "certificate_id": certificate_id,
                "href": href,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        certificate_id = d.pop("certificate_id")

        href = d.pop("href")

        directory_listing_marks_built_on_tubebe = cls(
            certificate_id=certificate_id,
            href=href,
        )

        return directory_listing_marks_built_on_tubebe
