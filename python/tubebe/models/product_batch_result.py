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
    from ..models.product_batch_result_results_item import ProductBatchResultResultsItem


T = TypeVar("T", bound="ProductBatchResult")


@_attrs_define
class ProductBatchResult:
    object_: Literal["product_batch"]
    rows: int
    """ Items in the batch. """
    created: int
    updated: int
    unchanged: int
    rejected: int
    results: list[ProductBatchResultResultsItem]
    """ One per item, in request order. """
    created_at: datetime.datetime | Unset = UNSET
    """ When this batch ran. Only on GET /products/batches/{batch_id}. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_

        rows = self.rows

        created = self.created

        updated = self.updated

        unchanged = self.unchanged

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
                "created": created,
                "updated": updated,
                "unchanged": unchanged,
                "rejected": rejected,
                "results": results,
            }
        )
        if created_at is not UNSET:
            field_dict["created_at"] = created_at

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.product_batch_result_results_item import (
            ProductBatchResultResultsItem,
        )

        d = dict(src_dict)
        object_ = cast(Literal["product_batch"], d.pop("object"))
        if object_ != "product_batch":
            raise ValueError(
                f"object must match const 'product_batch', got '{object_}'"
            )

        rows = d.pop("rows")

        created = d.pop("created")

        updated = d.pop("updated")

        unchanged = d.pop("unchanged")

        rejected = d.pop("rejected")

        results = []
        _results = d.pop("results")
        for results_item_data in _results:
            results_item = ProductBatchResultResultsItem.from_dict(results_item_data)

            results.append(results_item)

        _created_at = d.pop("created_at", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at, Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)

        product_batch_result = cls(
            object_=object_,
            rows=rows,
            created=created,
            updated=updated,
            unchanged=unchanged,
            rejected=rejected,
            results=results,
            created_at=created_at,
        )

        product_batch_result.additional_properties = d
        return product_batch_result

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
