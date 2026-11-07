# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.lot_create_kind import LotCreateKind, check_lot_create_kind
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.quantity import Quantity


T = TypeVar("T", bound="LotCreate")


@_attrs_define
class LotCreate:
    product_id: str
    """ One of your own products, with a GTIN. """
    lot_code: str
    """ GS1 AI (10): 1 to 20 characters of GS1 set 82. """
    kind: LotCreateKind
    quantity: Quantity
    origin_id: str | Unset = UNSET
    """ Required for a harvest lot. """
    location_id: str | Unset = UNSET
    """ Where it was created (a pack house); one of your locations. """
    harvested_on: datetime.date | Unset = UNSET
    packed_on: datetime.date | Unset = UNSET
    best_before: datetime.date | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        product_id = self.product_id

        lot_code = self.lot_code

        kind: str = self.kind

        quantity = self.quantity.to_dict()

        origin_id = self.origin_id

        location_id = self.location_id

        harvested_on: str | Unset = UNSET
        if not isinstance(self.harvested_on, Unset):
            harvested_on = self.harvested_on.isoformat()

        packed_on: str | Unset = UNSET
        if not isinstance(self.packed_on, Unset):
            packed_on = self.packed_on.isoformat()

        best_before: str | Unset = UNSET
        if not isinstance(self.best_before, Unset):
            best_before = self.best_before.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "product_id": product_id,
                "lot_code": lot_code,
                "kind": kind,
                "quantity": quantity,
            }
        )
        if origin_id is not UNSET:
            field_dict["origin_id"] = origin_id
        if location_id is not UNSET:
            field_dict["location_id"] = location_id
        if harvested_on is not UNSET:
            field_dict["harvested_on"] = harvested_on
        if packed_on is not UNSET:
            field_dict["packed_on"] = packed_on
        if best_before is not UNSET:
            field_dict["best_before"] = best_before

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.quantity import Quantity

        d = dict(src_dict)
        product_id = d.pop("product_id")

        lot_code = d.pop("lot_code")

        kind = check_lot_create_kind(d.pop("kind"))

        quantity = Quantity.from_dict(d.pop("quantity"))

        origin_id = d.pop("origin_id", UNSET)

        location_id = d.pop("location_id", UNSET)

        _harvested_on = d.pop("harvested_on", UNSET)
        harvested_on: datetime.date | Unset
        if isinstance(_harvested_on, Unset):
            harvested_on = UNSET
        else:
            harvested_on = datetime.date.fromisoformat(_harvested_on)

        _packed_on = d.pop("packed_on", UNSET)
        packed_on: datetime.date | Unset
        if isinstance(_packed_on, Unset):
            packed_on = UNSET
        else:
            packed_on = datetime.date.fromisoformat(_packed_on)

        _best_before = d.pop("best_before", UNSET)
        best_before: datetime.date | Unset
        if isinstance(_best_before, Unset):
            best_before = UNSET
        else:
            best_before = datetime.date.fromisoformat(_best_before)

        lot_create = cls(
            product_id=product_id,
            lot_code=lot_code,
            kind=kind,
            quantity=quantity,
            origin_id=origin_id,
            location_id=location_id,
            harvested_on=harvested_on,
            packed_on=packed_on,
            best_before=best_before,
        )

        return lot_create
