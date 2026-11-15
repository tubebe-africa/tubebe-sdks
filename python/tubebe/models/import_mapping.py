# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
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

from ..models.import_mapping_kind import ImportMappingKind, check_import_mapping_kind

if TYPE_CHECKING:
    from ..models.import_mapping_column import ImportMappingColumn


T = TypeVar("T", bound="ImportMapping")


@_attrs_define
class ImportMapping:
    id: str
    object_: Literal["import_mapping"]
    kind: ImportMappingKind
    name: str
    version: int
    """ 1 for the first save of a name, then one more each save. """
    columns: list[ImportMappingColumn]
    created_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        object_ = self.object_

        kind: str = self.kind

        name = self.name

        version = self.version

        columns = []
        for columns_item_data in self.columns:
            columns_item = columns_item_data.to_dict()
            columns.append(columns_item)

        created_at = self.created_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "object": object_,
                "kind": kind,
                "name": name,
                "version": version,
                "columns": columns,
                "created_at": created_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.import_mapping_column import ImportMappingColumn

        d = dict(src_dict)
        id = d.pop("id")

        object_ = cast(Literal["import_mapping"], d.pop("object"))
        if object_ != "import_mapping":
            raise ValueError(
                f"object must match const 'import_mapping', got '{object_}'"
            )

        kind = check_import_mapping_kind(d.pop("kind"))

        name = d.pop("name")

        version = d.pop("version")

        columns = []
        _columns = d.pop("columns")
        for columns_item_data in _columns:
            columns_item = ImportMappingColumn.from_dict(columns_item_data)

            columns.append(columns_item)

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        import_mapping = cls(
            id=id,
            object_=object_,
            kind=kind,
            name=name,
            version=version,
            columns=columns,
            created_at=created_at,
        )

        import_mapping.additional_properties = d
        return import_mapping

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
