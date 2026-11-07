# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.product_batch_mode import ProductBatchMode, check_product_batch_mode
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.product_create import ProductCreate


T = TypeVar("T", bound="ProductBatch")


@_attrs_define
class ProductBatch:
    """A catalogue import (POST /products/batches). Each item is applied on its own, in order."""

    mode: ProductBatchMode
    """ create: every item creates a product (an SKU you already use is rejected with duplicate_sku). upsert: every
    item needs an sku; one of your products with that SKU is updated (or left unchanged), otherwise the product is
    created. """
    items: list[ProductCreate]
    batch_id: str | Unset = UNSET
    """ Your ID for this batch (for example the file and its part). The same batch sent again with it answers the
    first run's results without applying anything; a different batch with it is refused (batch_id_reused). Give each
    part of a split file its own. """

    def to_dict(self) -> dict[str, Any]:
        mode: str = self.mode

        items = []
        for items_item_data in self.items:
            items_item = items_item_data.to_dict()
            items.append(items_item)

        batch_id = self.batch_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "mode": mode,
                "items": items,
            }
        )
        if batch_id is not UNSET:
            field_dict["batch_id"] = batch_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.product_create import ProductCreate

        d = dict(src_dict)
        mode = check_product_batch_mode(d.pop("mode"))

        items = []
        _items = d.pop("items")
        for items_item_data in _items:
            items_item = ProductCreate.from_dict(items_item_data)

            items.append(items_item)

        batch_id = d.pop("batch_id", UNSET)

        product_batch = cls(
            mode=mode,
            items=items,
            batch_id=batch_id,
        )

        return product_batch
