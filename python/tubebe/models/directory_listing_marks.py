# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

if TYPE_CHECKING:
    from ..models.directory_listing_marks_built_on_tubebe import (
        DirectoryListingMarksBuiltOnTubebe,
    )


T = TypeVar("T", bound="DirectoryListingMarks")


@_attrs_define
class DirectoryListingMarks:
    """The two existing marks only (DS-327, Brand Bible section 51): computed, never stored or partner-typed."""

    built_on_tubebe: DirectoryListingMarksBuiltOnTubebe
    powered_by_tubebe: bool

    def to_dict(self) -> dict[str, Any]:
        built_on_tubebe = self.built_on_tubebe.to_dict()

        powered_by_tubebe = self.powered_by_tubebe

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "built_on_tubebe": built_on_tubebe,
                "powered_by_tubebe": powered_by_tubebe,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.directory_listing_marks_built_on_tubebe import (
            DirectoryListingMarksBuiltOnTubebe,
        )

        d = dict(src_dict)
        built_on_tubebe = DirectoryListingMarksBuiltOnTubebe.from_dict(
            d.pop("built_on_tubebe")
        )

        powered_by_tubebe = d.pop("powered_by_tubebe")

        directory_listing_marks = cls(
            built_on_tubebe=built_on_tubebe,
            powered_by_tubebe=powered_by_tubebe,
        )

        return directory_listing_marks
