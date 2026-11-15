# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from typing_extensions import Self

T = TypeVar("T", bound="ImportMappingColumn")


@_attrs_define
class ImportMappingColumn:
    """One column of your file and the template field it fills; target null ignores the column."""

    source: str
    """ The heading as it is in your file. """
    target: None | str
    """ The template field it maps to (its API field name), or null to ignore the column. """

    def to_dict(self) -> dict[str, Any]:
        source = self.source

        target: None | str
        target = self.target

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "source": source,
                "target": target,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        source = d.pop("source")

        def _parse_target(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        target = _parse_target(d.pop("target"))

        import_mapping_column = cls(
            source=source,
            target=target,
        )

        return import_mapping_column
