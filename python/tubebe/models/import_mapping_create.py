# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.import_mapping_create_kind import (
    ImportMappingCreateKind,
    check_import_mapping_create_kind,
)

if TYPE_CHECKING:
    from ..models.import_mapping_column import ImportMappingColumn


T = TypeVar("T", bound="ImportMappingCreate")


@_attrs_define
class ImportMappingCreate:
    kind: ImportMappingCreateKind
    """ The kind of file the mapping is for (prices are offers). """
    name: str
    """ Your name for it, for example the system the file comes from. Saving the same name again makes the next
    version. """
    columns: list[ImportMappingColumn]
    """ Every column of the file, each source once. """

    def to_dict(self) -> dict[str, Any]:
        kind: str = self.kind

        name = self.name

        columns = []
        for columns_item_data in self.columns:
            columns_item = columns_item_data.to_dict()
            columns.append(columns_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "kind": kind,
                "name": name,
                "columns": columns,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.import_mapping_column import ImportMappingColumn

        d = dict(src_dict)
        kind = check_import_mapping_create_kind(d.pop("kind"))

        name = d.pop("name")

        columns = []
        _columns = d.pop("columns")
        for columns_item_data in _columns:
            columns_item = ImportMappingColumn.from_dict(columns_item_data)

            columns.append(columns_item)

        import_mapping_create = cls(
            kind=kind,
            name=name,
            columns=columns,
        )

        return import_mapping_create
