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

from ..models.inventory_exception_kind import (
    InventoryExceptionKind,
    check_inventory_exception_kind,
)
from ..models.inventory_exception_status import (
    InventoryExceptionStatus,
    check_inventory_exception_status,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.inventory_exception_details import InventoryExceptionDetails


T = TypeVar("T", bound="InventoryException")


@_attrs_define
class InventoryException:
    """Something a person must reconcile after a sync. negative_available: a movement took available stock below zero.
    late_count: a count arrived after movements that happened later had already been recorded; it was applied as of its
    own time, and the details show the arithmetic. recalled_batch: stock of a batch under an active recall was received,
    sold, released from quarantine or transferred in (details: recall_id, gtin, batch, movement_type); quarantine or
    return it as the recall says. external_drift: a count from the external system that is the outlet's stock of record
    differs from the synced ledger beyond the outlet's drift tolerance (details: counted, synced_on_hand, difference,
    tolerance_quantity, tolerance_percent, connection_id); the count was applied, so find the sync that was missed.
    switch_opening_variance: the opening balance of a stock-authority switch differs from the previous ledger (details:
    switch_id, previous_on_hand, opening_on_hand, difference).

    """

    id: str
    object_: Literal["inventory_exception"]
    stock_item_id: str
    location_id: str
    product_id: str
    movement_id: str
    kind: InventoryExceptionKind
    """ Clients must tolerate new values. """
    details: InventoryExceptionDetails
    status: InventoryExceptionStatus
    created_at: datetime.datetime
    resolution: None | str | Unset = UNSET
    resolved_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        object_ = self.object_

        stock_item_id = self.stock_item_id

        location_id = self.location_id

        product_id = self.product_id

        movement_id = self.movement_id

        kind: str = self.kind

        details = self.details.to_dict()

        status: str = self.status

        created_at = self.created_at.isoformat()

        resolution: None | str | Unset
        if isinstance(self.resolution, Unset):
            resolution = UNSET
        else:
            resolution = self.resolution

        resolved_at: None | str | Unset
        if isinstance(self.resolved_at, Unset):
            resolved_at = UNSET
        elif isinstance(self.resolved_at, datetime.datetime):
            resolved_at = self.resolved_at.isoformat()
        else:
            resolved_at = self.resolved_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "object": object_,
                "stock_item_id": stock_item_id,
                "location_id": location_id,
                "product_id": product_id,
                "movement_id": movement_id,
                "kind": kind,
                "details": details,
                "status": status,
                "created_at": created_at,
            }
        )
        if resolution is not UNSET:
            field_dict["resolution"] = resolution
        if resolved_at is not UNSET:
            field_dict["resolved_at"] = resolved_at

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.inventory_exception_details import (
            InventoryExceptionDetails,
        )

        d = dict(src_dict)
        id = d.pop("id")

        object_ = cast(Literal["inventory_exception"], d.pop("object"))
        if object_ != "inventory_exception":
            raise ValueError(
                f"object must match const 'inventory_exception', got '{object_}'"
            )

        stock_item_id = d.pop("stock_item_id")

        location_id = d.pop("location_id")

        product_id = d.pop("product_id")

        movement_id = d.pop("movement_id")

        kind = check_inventory_exception_kind(d.pop("kind"))

        details = InventoryExceptionDetails.from_dict(d.pop("details"))

        status = check_inventory_exception_status(d.pop("status"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        def _parse_resolution(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        resolution = _parse_resolution(d.pop("resolution", UNSET))

        def _parse_resolved_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                resolved_at_type_0 = datetime.datetime.fromisoformat(data)

                return resolved_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        resolved_at = _parse_resolved_at(d.pop("resolved_at", UNSET))

        inventory_exception = cls(
            id=id,
            object_=object_,
            stock_item_id=stock_item_id,
            location_id=location_id,
            product_id=product_id,
            movement_id=movement_id,
            kind=kind,
            details=details,
            status=status,
            created_at=created_at,
            resolution=resolution,
            resolved_at=resolved_at,
        )

        inventory_exception.additional_properties = d
        return inventory_exception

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
