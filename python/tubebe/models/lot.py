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

from ..models.lot_kind import LotKind, check_lot_kind
from ..models.lot_status import LotStatus, check_lot_status
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.lot_inventory_item import LotInventoryItem
    from ..models.quantity import Quantity


T = TypeVar("T", bound="Lot")


@_attrs_define
class Lot:
    """A lot: a GTIN-14 plus a lot code (GS1 AI 10) of one owner. Its stock is the inventory batch with the same GTIN and
    batch (inventory, GET /lots/{id} only), never a copy.

    """

    id: str
    object_: Literal["lot"]
    product_id: str
    gtin: str
    lot_code: str
    kind: LotKind
    quantity: Quantity
    digital_link: str
    """ The GS1 Digital Link URI of the lot class. """
    status: LotStatus
    created_at: datetime.datetime
    updated_at: datetime.datetime
    product_name: None | str | Unset = UNSET
    origin_id: None | str | Unset = UNSET
    location_id: None | str | Unset = UNSET
    harvested_on: datetime.date | None | Unset = UNSET
    packed_on: datetime.date | None | Unset = UNSET
    best_before: datetime.date | None | Unset = UNSET
    created_by_transformation: None | str | Unset = UNSET
    inventory: list[LotInventoryItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        object_ = self.object_

        product_id = self.product_id

        gtin = self.gtin

        lot_code = self.lot_code

        kind: str = self.kind

        quantity = self.quantity.to_dict()

        digital_link = self.digital_link

        status: str = self.status

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        product_name: None | str | Unset
        if isinstance(self.product_name, Unset):
            product_name = UNSET
        else:
            product_name = self.product_name

        origin_id: None | str | Unset
        if isinstance(self.origin_id, Unset):
            origin_id = UNSET
        else:
            origin_id = self.origin_id

        location_id: None | str | Unset
        if isinstance(self.location_id, Unset):
            location_id = UNSET
        else:
            location_id = self.location_id

        harvested_on: None | str | Unset
        if isinstance(self.harvested_on, Unset):
            harvested_on = UNSET
        elif isinstance(self.harvested_on, datetime.date):
            harvested_on = self.harvested_on.isoformat()
        else:
            harvested_on = self.harvested_on

        packed_on: None | str | Unset
        if isinstance(self.packed_on, Unset):
            packed_on = UNSET
        elif isinstance(self.packed_on, datetime.date):
            packed_on = self.packed_on.isoformat()
        else:
            packed_on = self.packed_on

        best_before: None | str | Unset
        if isinstance(self.best_before, Unset):
            best_before = UNSET
        elif isinstance(self.best_before, datetime.date):
            best_before = self.best_before.isoformat()
        else:
            best_before = self.best_before

        created_by_transformation: None | str | Unset
        if isinstance(self.created_by_transformation, Unset):
            created_by_transformation = UNSET
        else:
            created_by_transformation = self.created_by_transformation

        inventory: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.inventory, Unset):
            inventory = []
            for inventory_item_data in self.inventory:
                inventory_item = inventory_item_data.to_dict()
                inventory.append(inventory_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "object": object_,
                "product_id": product_id,
                "gtin": gtin,
                "lot_code": lot_code,
                "kind": kind,
                "quantity": quantity,
                "digital_link": digital_link,
                "status": status,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )
        if product_name is not UNSET:
            field_dict["product_name"] = product_name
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
        if created_by_transformation is not UNSET:
            field_dict["created_by_transformation"] = created_by_transformation
        if inventory is not UNSET:
            field_dict["inventory"] = inventory

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.lot_inventory_item import LotInventoryItem
        from ..models.quantity import Quantity

        d = dict(src_dict)
        id = d.pop("id")

        object_ = cast(Literal["lot"], d.pop("object"))
        if object_ != "lot":
            raise ValueError(f"object must match const 'lot', got '{object_}'")

        product_id = d.pop("product_id")

        gtin = d.pop("gtin")

        lot_code = d.pop("lot_code")

        kind = check_lot_kind(d.pop("kind"))

        quantity = Quantity.from_dict(d.pop("quantity"))

        digital_link = d.pop("digital_link")

        status = check_lot_status(d.pop("status"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        def _parse_product_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        product_name = _parse_product_name(d.pop("product_name", UNSET))

        def _parse_origin_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        origin_id = _parse_origin_id(d.pop("origin_id", UNSET))

        def _parse_location_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        location_id = _parse_location_id(d.pop("location_id", UNSET))

        def _parse_harvested_on(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_nullable_date_type_0 = datetime.date.fromisoformat(
                    data
                )

                return componentsschemas_nullable_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        harvested_on = _parse_harvested_on(d.pop("harvested_on", UNSET))

        def _parse_packed_on(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_nullable_date_type_0 = datetime.date.fromisoformat(
                    data
                )

                return componentsschemas_nullable_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        packed_on = _parse_packed_on(d.pop("packed_on", UNSET))

        def _parse_best_before(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_nullable_date_type_0 = datetime.date.fromisoformat(
                    data
                )

                return componentsschemas_nullable_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        best_before = _parse_best_before(d.pop("best_before", UNSET))

        def _parse_created_by_transformation(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        created_by_transformation = _parse_created_by_transformation(
            d.pop("created_by_transformation", UNSET)
        )

        _inventory = d.pop("inventory", UNSET)
        inventory: list[LotInventoryItem] | Unset = UNSET
        if _inventory is not UNSET:
            inventory = []
            for inventory_item_data in _inventory:
                inventory_item = LotInventoryItem.from_dict(inventory_item_data)

                inventory.append(inventory_item)

        lot = cls(
            id=id,
            object_=object_,
            product_id=product_id,
            gtin=gtin,
            lot_code=lot_code,
            kind=kind,
            quantity=quantity,
            digital_link=digital_link,
            status=status,
            created_at=created_at,
            updated_at=updated_at,
            product_name=product_name,
            origin_id=origin_id,
            location_id=location_id,
            harvested_on=harvested_on,
            packed_on=packed_on,
            best_before=best_before,
            created_by_transformation=created_by_transformation,
            inventory=inventory,
        )

        lot.additional_properties = d
        return lot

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
