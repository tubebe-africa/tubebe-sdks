# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.offer_batch_item import OfferBatchItem


T = TypeVar("T", bound="OfferBatch")


@_attrs_define
class OfferBatch:
    """A price list import (POST /offers/batches). Each item is applied on its own, in order."""

    items: list[OfferBatchItem]
    batch_id: str | Unset = UNSET
    """ Your ID for this batch. The same batch sent again with it answers the first run's results without publishing
    anything; a different batch with it is refused (batch_id_reused). """

    def to_dict(self) -> dict[str, Any]:
        items = []
        for items_item_data in self.items:
            items_item = items_item_data.to_dict()
            items.append(items_item)

        batch_id = self.batch_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "items": items,
            }
        )
        if batch_id is not UNSET:
            field_dict["batch_id"] = batch_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.offer_batch_item import OfferBatchItem

        d = dict(src_dict)
        items = []
        _items = d.pop("items")
        for items_item_data in _items:
            items_item = OfferBatchItem.from_dict(items_item_data)

            items.append(items_item)

        batch_id = d.pop("batch_id", UNSET)

        offer_batch = cls(
            items=items,
            batch_id=batch_id,
        )

        return offer_batch
