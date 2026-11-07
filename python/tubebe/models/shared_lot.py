# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.shared_lot_product import SharedLotProduct
    from ..models.shared_place import SharedPlace
    from ..models.shared_quantity import SharedQuantity


T = TypeVar("T", bound="SharedLot")


@_attrs_define
class SharedLot:
    id: str | Unset = UNSET
    gtin: str | Unset = UNSET
    lot_code: str | Unset = UNSET
    kind: str | Unset = UNSET
    product: SharedLotProduct | Unset = UNSET
    quantity: SharedQuantity | Unset = UNSET
    harvested_on: str | Unset = UNSET
    packed_on: str | Unset = UNSET
    best_before: str | Unset = UNSET
    in_consignment: bool | Unset = UNSET
    consignment_quantity: SharedQuantity | Unset = UNSET
    packages: int | Unset = UNSET
    sscc: str | Unset = UNSET
    origin: SharedPlace | Unset = UNSET
    location: SharedPlace | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        gtin = self.gtin

        lot_code = self.lot_code

        kind = self.kind

        product: dict[str, Any] | Unset = UNSET
        if not isinstance(self.product, Unset):
            product = self.product.to_dict()

        quantity: dict[str, Any] | Unset = UNSET
        if not isinstance(self.quantity, Unset):
            quantity = self.quantity.to_dict()

        harvested_on = self.harvested_on

        packed_on = self.packed_on

        best_before = self.best_before

        in_consignment = self.in_consignment

        consignment_quantity: dict[str, Any] | Unset = UNSET
        if not isinstance(self.consignment_quantity, Unset):
            consignment_quantity = self.consignment_quantity.to_dict()

        packages = self.packages

        sscc = self.sscc

        origin: dict[str, Any] | Unset = UNSET
        if not isinstance(self.origin, Unset):
            origin = self.origin.to_dict()

        location: dict[str, Any] | Unset = UNSET
        if not isinstance(self.location, Unset):
            location = self.location.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if gtin is not UNSET:
            field_dict["gtin"] = gtin
        if lot_code is not UNSET:
            field_dict["lot_code"] = lot_code
        if kind is not UNSET:
            field_dict["kind"] = kind
        if product is not UNSET:
            field_dict["product"] = product
        if quantity is not UNSET:
            field_dict["quantity"] = quantity
        if harvested_on is not UNSET:
            field_dict["harvested_on"] = harvested_on
        if packed_on is not UNSET:
            field_dict["packed_on"] = packed_on
        if best_before is not UNSET:
            field_dict["best_before"] = best_before
        if in_consignment is not UNSET:
            field_dict["in_consignment"] = in_consignment
        if consignment_quantity is not UNSET:
            field_dict["consignment_quantity"] = consignment_quantity
        if packages is not UNSET:
            field_dict["packages"] = packages
        if sscc is not UNSET:
            field_dict["sscc"] = sscc
        if origin is not UNSET:
            field_dict["origin"] = origin
        if location is not UNSET:
            field_dict["location"] = location

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.shared_lot_product import SharedLotProduct
        from ..models.shared_place import SharedPlace
        from ..models.shared_quantity import SharedQuantity

        d = dict(src_dict)
        id = d.pop("id", UNSET)

        gtin = d.pop("gtin", UNSET)

        lot_code = d.pop("lot_code", UNSET)

        kind = d.pop("kind", UNSET)

        _product = d.pop("product", UNSET)
        product: SharedLotProduct | Unset
        if isinstance(_product, Unset):
            product = UNSET
        else:
            product = SharedLotProduct.from_dict(_product)

        _quantity = d.pop("quantity", UNSET)
        quantity: SharedQuantity | Unset
        if isinstance(_quantity, Unset):
            quantity = UNSET
        else:
            quantity = SharedQuantity.from_dict(_quantity)

        harvested_on = d.pop("harvested_on", UNSET)

        packed_on = d.pop("packed_on", UNSET)

        best_before = d.pop("best_before", UNSET)

        in_consignment = d.pop("in_consignment", UNSET)

        _consignment_quantity = d.pop("consignment_quantity", UNSET)
        consignment_quantity: SharedQuantity | Unset
        if isinstance(_consignment_quantity, Unset):
            consignment_quantity = UNSET
        else:
            consignment_quantity = SharedQuantity.from_dict(_consignment_quantity)

        packages = d.pop("packages", UNSET)

        sscc = d.pop("sscc", UNSET)

        _origin = d.pop("origin", UNSET)
        origin: SharedPlace | Unset
        if isinstance(_origin, Unset):
            origin = UNSET
        else:
            origin = SharedPlace.from_dict(_origin)

        _location = d.pop("location", UNSET)
        location: SharedPlace | Unset
        if isinstance(_location, Unset):
            location = UNSET
        else:
            location = SharedPlace.from_dict(_location)

        shared_lot = cls(
            id=id,
            gtin=gtin,
            lot_code=lot_code,
            kind=kind,
            product=product,
            quantity=quantity,
            harvested_on=harvested_on,
            packed_on=packed_on,
            best_before=best_before,
            in_consignment=in_consignment,
            consignment_quantity=consignment_quantity,
            packages=packages,
            sscc=sscc,
            origin=origin,
            location=location,
        )

        return shared_lot
