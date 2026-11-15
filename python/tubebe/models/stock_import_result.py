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

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.stock_import_result_results_item import StockImportResultResultsItem


T = TypeVar("T", bound="StockImportResult")


@_attrs_define
class StockImportResult:
    object_: Literal["stock_import"]
    rows: int
    """ Data rows in the file. """
    recorded: int
    duplicates: int
    rejected: int
    results: list[StockImportResultResultsItem]
    """ One per data row, in file order. """
    created_at: datetime.datetime | Unset = UNSET
    """ When this import ran. Only on GET /inventory/stock-imports/{import_id}. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_

        rows = self.rows

        recorded = self.recorded

        duplicates = self.duplicates

        rejected = self.rejected

        results = []
        for results_item_data in self.results:
            results_item = results_item_data.to_dict()
            results.append(results_item)

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "rows": rows,
                "recorded": recorded,
                "duplicates": duplicates,
                "rejected": rejected,
                "results": results,
            }
        )
        if created_at is not UNSET:
            field_dict["created_at"] = created_at

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.stock_import_result_results_item import (
            StockImportResultResultsItem,
        )

        d = dict(src_dict)
        object_ = cast(Literal["stock_import"], d.pop("object"))
        if object_ != "stock_import":
            raise ValueError(f"object must match const 'stock_import', got '{object_}'")

        rows = d.pop("rows")

        recorded = d.pop("recorded")

        duplicates = d.pop("duplicates")

        rejected = d.pop("rejected")

        results = []
        _results = d.pop("results")
        for results_item_data in _results:
            results_item = StockImportResultResultsItem.from_dict(results_item_data)

            results.append(results_item)

        _created_at = d.pop("created_at", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at, Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)

        stock_import_result = cls(
            object_=object_,
            rows=rows,
            recorded=recorded,
            duplicates=duplicates,
            rejected=rejected,
            results=results,
            created_at=created_at,
        )

        stock_import_result.additional_properties = d
        return stock_import_result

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
