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

if TYPE_CHECKING:
    from ..models.quantity import Quantity
    from ..models.stock_movement import StockMovement


T = TypeVar("T", bound="StockTransfer")


@_attrs_define
class StockTransfer:
    """Stock moved between two of your outlets in one step (a transfer_out and a transfer_in movement)."""

    id: str
    object_: Literal["stock_transfer"]
    product_id: str
    from_location_id: str
    to_location_id: str
    quantity: Quantity
    out_movement: StockMovement
    """ One committed stock operation (append-only). Effects on on_hand: receipt +, sale −, return +, adjustment ±
    (signed quantity via `direction`), count sets the balance as of `occurred_at`, quarantine and release move stock
    between available and quarantined (on_hand unchanged), disposal removes quarantined stock. """
    in_movement: StockMovement
    """ One committed stock operation (append-only). Effects on on_hand: receipt +, sale −, return +, adjustment ±
    (signed quantity via `direction`), count sets the balance as of `occurred_at`, quarantine and release move stock
    between available and quarantined (on_hand unchanged), disposal removes quarantined stock. """
    created_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        object_ = self.object_

        product_id = self.product_id

        from_location_id = self.from_location_id

        to_location_id = self.to_location_id

        quantity = self.quantity.to_dict()

        out_movement = self.out_movement.to_dict()

        in_movement = self.in_movement.to_dict()

        created_at = self.created_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "object": object_,
                "product_id": product_id,
                "from_location_id": from_location_id,
                "to_location_id": to_location_id,
                "quantity": quantity,
                "out_movement": out_movement,
                "in_movement": in_movement,
                "created_at": created_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.quantity import Quantity
        from ..models.stock_movement import StockMovement

        d = dict(src_dict)
        id = d.pop("id")

        object_ = cast(Literal["stock_transfer"], d.pop("object"))
        if object_ != "stock_transfer":
            raise ValueError(
                f"object must match const 'stock_transfer', got '{object_}'"
            )

        product_id = d.pop("product_id")

        from_location_id = d.pop("from_location_id")

        to_location_id = d.pop("to_location_id")

        quantity = Quantity.from_dict(d.pop("quantity"))

        out_movement = StockMovement.from_dict(d.pop("out_movement"))

        in_movement = StockMovement.from_dict(d.pop("in_movement"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        stock_transfer = cls(
            id=id,
            object_=object_,
            product_id=product_id,
            from_location_id=from_location_id,
            to_location_id=to_location_id,
            quantity=quantity,
            out_movement=out_movement,
            in_movement=in_movement,
            created_at=created_at,
        )

        stock_transfer.additional_properties = d
        return stock_transfer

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
