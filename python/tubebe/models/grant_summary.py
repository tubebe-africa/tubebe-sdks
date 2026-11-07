# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

T = TypeVar("T", bound="GrantSummary")


@_attrs_define
class GrantSummary:
    """The sentence the grantor confirmed, in English and Kiswahili, stored with the grant (DG-5.3)."""

    en: str
    sw: str

    def to_dict(self) -> dict[str, Any]:
        en = self.en

        sw = self.sw

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "en": en,
                "sw": sw,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        en = d.pop("en")

        sw = d.pop("sw")

        grant_summary = cls(
            en=en,
            sw=sw,
        )

        return grant_summary
