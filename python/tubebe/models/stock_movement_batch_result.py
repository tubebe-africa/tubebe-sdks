# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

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

if TYPE_CHECKING:
    from ..models.stock_movement_batch_result_results_item import (
        StockMovementBatchResultResultsItem,
    )


T = TypeVar("T", bound="StockMovementBatchResult")


@_attrs_define
class StockMovementBatchResult:
    object_: Literal["stock_movement_batch"]
    recorded: int
    duplicates: int
    rejected: int
    results: list[StockMovementBatchResultResultsItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_

        recorded = self.recorded

        duplicates = self.duplicates

        rejected = self.rejected

        results = []
        for results_item_data in self.results:
            results_item = results_item_data.to_dict()
            results.append(results_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "recorded": recorded,
                "duplicates": duplicates,
                "rejected": rejected,
                "results": results,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.stock_movement_batch_result_results_item import (
            StockMovementBatchResultResultsItem,
        )

        d = dict(src_dict)
        object_ = cast(Literal["stock_movement_batch"], d.pop("object"))
        if object_ != "stock_movement_batch":
            raise ValueError(
                f"object must match const 'stock_movement_batch', got '{object_}'"
            )

        recorded = d.pop("recorded")

        duplicates = d.pop("duplicates")

        rejected = d.pop("rejected")

        results = []
        _results = d.pop("results")
        for results_item_data in _results:
            results_item = StockMovementBatchResultResultsItem.from_dict(
                results_item_data
            )

            results.append(results_item)

        stock_movement_batch_result = cls(
            object_=object_,
            recorded=recorded,
            duplicates=duplicates,
            rejected=rejected,
            results=results,
        )

        stock_movement_batch_result.additional_properties = d
        return stock_movement_batch_result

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
