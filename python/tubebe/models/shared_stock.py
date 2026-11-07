# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import (
    Any,
    Literal,
    TypeVar,
    cast,
)

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="SharedStock")


@_attrs_define
class SharedStock:
    """What a supplier sees of a retailer's stock item under a stock_levels authorisation."""

    object_: Literal["shared_stock"]
    stock_item_id: str
    authorization_id: str
    organization_id: str
    """ The retailer. """
    location_id: str
    product_id: str
    """ Always one of your own products. """
    unit: str
    on_hand: str
    available: str
    incoming: str
    below_reorder_point: bool
    updated_at: datetime.datetime
    reorder_point: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_

        stock_item_id = self.stock_item_id

        authorization_id = self.authorization_id

        organization_id = self.organization_id

        location_id = self.location_id

        product_id = self.product_id

        unit = self.unit

        on_hand = self.on_hand

        available = self.available

        incoming = self.incoming

        below_reorder_point = self.below_reorder_point

        updated_at = self.updated_at.isoformat()

        reorder_point: None | str | Unset
        if isinstance(self.reorder_point, Unset):
            reorder_point = UNSET
        else:
            reorder_point = self.reorder_point

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "stock_item_id": stock_item_id,
                "authorization_id": authorization_id,
                "organization_id": organization_id,
                "location_id": location_id,
                "product_id": product_id,
                "unit": unit,
                "on_hand": on_hand,
                "available": available,
                "incoming": incoming,
                "below_reorder_point": below_reorder_point,
                "updated_at": updated_at,
            }
        )
        if reorder_point is not UNSET:
            field_dict["reorder_point"] = reorder_point

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        object_ = cast(Literal["shared_stock"], d.pop("object"))
        if object_ != "shared_stock":
            raise ValueError(f"object must match const 'shared_stock', got '{object_}'")

        stock_item_id = d.pop("stock_item_id")

        authorization_id = d.pop("authorization_id")

        organization_id = d.pop("organization_id")

        location_id = d.pop("location_id")

        product_id = d.pop("product_id")

        unit = d.pop("unit")

        on_hand = d.pop("on_hand")

        available = d.pop("available")

        incoming = d.pop("incoming")

        below_reorder_point = d.pop("below_reorder_point")

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        def _parse_reorder_point(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reorder_point = _parse_reorder_point(d.pop("reorder_point", UNSET))

        shared_stock = cls(
            object_=object_,
            stock_item_id=stock_item_id,
            authorization_id=authorization_id,
            organization_id=organization_id,
            location_id=location_id,
            product_id=product_id,
            unit=unit,
            on_hand=on_hand,
            available=available,
            incoming=incoming,
            below_reorder_point=below_reorder_point,
            updated_at=updated_at,
            reorder_point=reorder_point,
        )

        shared_stock.additional_properties = d
        return shared_stock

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
