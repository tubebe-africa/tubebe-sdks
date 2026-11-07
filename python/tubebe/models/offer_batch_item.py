# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.metadata import Metadata
    from ..models.money import Money
    from ..models.quantity import Quantity


T = TypeVar("T", bound="OfferBatchItem")


@_attrs_define
class OfferBatchItem:
    """An OfferCreate whose product is named by product_id or by sku (exactly one)."""

    unit_price: Money
    """ A monetary amount. `amount` is a decimal string, never a float. """
    product_id: str | Unset = UNSET
    sku: str | Unset = UNSET
    """ The SKU of one of your own products (unknown_sku otherwise). """
    buyer_id: str | Unset = UNSET
    min_quantity: Quantity | Unset = UNSET
    valid_from: datetime.date | Unset = UNSET
    valid_to: datetime.date | Unset = UNSET
    metadata: Metadata | Unset = UNSET
    """ Up to 50 caller-defined string pairs for your own references. Never interpreted by Tubebe. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        unit_price = self.unit_price.to_dict()

        product_id = self.product_id

        sku = self.sku

        buyer_id = self.buyer_id

        min_quantity: dict[str, Any] | Unset = UNSET
        if not isinstance(self.min_quantity, Unset):
            min_quantity = self.min_quantity.to_dict()

        valid_from: str | Unset = UNSET
        if not isinstance(self.valid_from, Unset):
            valid_from = self.valid_from.isoformat()

        valid_to: str | Unset = UNSET
        if not isinstance(self.valid_to, Unset):
            valid_to = self.valid_to.isoformat()

        metadata: dict[str, Any] | Unset = UNSET
        if not isinstance(self.metadata, Unset):
            metadata = self.metadata.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "unit_price": unit_price,
            }
        )
        if product_id is not UNSET:
            field_dict["product_id"] = product_id
        if sku is not UNSET:
            field_dict["sku"] = sku
        if buyer_id is not UNSET:
            field_dict["buyer_id"] = buyer_id
        if min_quantity is not UNSET:
            field_dict["min_quantity"] = min_quantity
        if valid_from is not UNSET:
            field_dict["valid_from"] = valid_from
        if valid_to is not UNSET:
            field_dict["valid_to"] = valid_to
        if metadata is not UNSET:
            field_dict["metadata"] = metadata

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.metadata import Metadata
        from ..models.money import Money
        from ..models.quantity import Quantity

        d = dict(src_dict)
        unit_price = Money.from_dict(d.pop("unit_price"))

        product_id = d.pop("product_id", UNSET)

        sku = d.pop("sku", UNSET)

        buyer_id = d.pop("buyer_id", UNSET)

        _min_quantity = d.pop("min_quantity", UNSET)
        min_quantity: Quantity | Unset
        if isinstance(_min_quantity, Unset):
            min_quantity = UNSET
        else:
            min_quantity = Quantity.from_dict(_min_quantity)

        _valid_from = d.pop("valid_from", UNSET)
        valid_from: datetime.date | Unset
        if isinstance(_valid_from, Unset):
            valid_from = UNSET
        else:
            valid_from = datetime.date.fromisoformat(_valid_from)

        _valid_to = d.pop("valid_to", UNSET)
        valid_to: datetime.date | Unset
        if isinstance(_valid_to, Unset):
            valid_to = UNSET
        else:
            valid_to = datetime.date.fromisoformat(_valid_to)

        _metadata = d.pop("metadata", UNSET)
        metadata: Metadata | Unset
        if isinstance(_metadata, Unset):
            metadata = UNSET
        else:
            metadata = Metadata.from_dict(_metadata)

        offer_batch_item = cls(
            unit_price=unit_price,
            product_id=product_id,
            sku=sku,
            buyer_id=buyer_id,
            min_quantity=min_quantity,
            valid_from=valid_from,
            valid_to=valid_to,
            metadata=metadata,
        )

        offer_batch_item.additional_properties = d
        return offer_batch_item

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
