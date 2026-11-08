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

from ..models.stock_item_freshness import StockItemFreshness, check_stock_item_freshness
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.stock_source import StockSource


T = TypeVar("T", bound="StockItem")


@_attrs_define
class StockItem:
    """The balance of one product at one outlet. available = on_hand − reserved − quarantined. reserved is stock held by
    reservations; incoming is what accepted purchase orders to this outlet still have to deliver.

    """

    id: str
    object_: Literal["stock_item"]
    location_id: str
    """ The outlet (one of your locations). """
    product_id: str
    """ Your product or a supplier product offered to you. """
    unit: str
    """ The product's base unit (UN/ECE Rec 20). """
    on_hand: str
    reserved: str
    incoming: str
    quarantined: str
    available: str
    below_reorder_point: bool
    created_at: datetime.datetime
    updated_at: datetime.datetime
    reorder_point: None | str | Unset = UNSET
    """ At or below this available quantity, stock_item.below_reorder_point is emitted. """
    last_movement_at: datetime.datetime | None | Unset = UNSET
    sequence: int | Unset = UNSET
    """ The stock item's change counter (the number in its ETag): greater after every later change. Events carry
    absolute balances, so a consumer of stock_item.updated keeps the balances with the highest sequence it has seen
    and ignores an older one that arrives late. """
    as_of: datetime.datetime | Unset = UNSET
    """ When these balances were read. Every change committed before this instant is included. """
    source: StockSource | Unset = UNSET
    """ Whose ledger a balance is. kind tubebe has no connection; kind external names the outlet's connection and
    its display name. """
    last_synced_at: datetime.datetime | Unset = UNSET
    """ External stock of record only: when Tubebe last received a successful sync of this outlet from its
    connection. Absent for a Tubebe-mastered outlet. """
    freshness: StockItemFreshness | Unset = UNSET
    """ live: Tubebe's ledger is the outlet's stock of record. synced: the balances come from the outlet's external
    system, synced within its staleness threshold. stale: no successful sync within the threshold (or its connection
    is disabled); never present these balances as available stock. unknown: no successful sync yet. An external
    outlet's balances are never live. Shown while connector_kit_enabled is on for your organisation (sandbox on,
    production off), and always for an outlet whose stock of record is external. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        object_ = self.object_

        location_id = self.location_id

        product_id = self.product_id

        unit = self.unit

        on_hand = self.on_hand

        reserved = self.reserved

        incoming = self.incoming

        quarantined = self.quarantined

        available = self.available

        below_reorder_point = self.below_reorder_point

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        reorder_point: None | str | Unset
        if isinstance(self.reorder_point, Unset):
            reorder_point = UNSET
        else:
            reorder_point = self.reorder_point

        last_movement_at: None | str | Unset
        if isinstance(self.last_movement_at, Unset):
            last_movement_at = UNSET
        elif isinstance(self.last_movement_at, datetime.datetime):
            last_movement_at = self.last_movement_at.isoformat()
        else:
            last_movement_at = self.last_movement_at

        sequence = self.sequence

        as_of: str | Unset = UNSET
        if not isinstance(self.as_of, Unset):
            as_of = self.as_of.isoformat()

        source: dict[str, Any] | Unset = UNSET
        if not isinstance(self.source, Unset):
            source = self.source.to_dict()

        last_synced_at: str | Unset = UNSET
        if not isinstance(self.last_synced_at, Unset):
            last_synced_at = self.last_synced_at.isoformat()

        freshness: str | Unset = UNSET
        if not isinstance(self.freshness, Unset):
            freshness = self.freshness

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "object": object_,
                "location_id": location_id,
                "product_id": product_id,
                "unit": unit,
                "on_hand": on_hand,
                "reserved": reserved,
                "incoming": incoming,
                "quarantined": quarantined,
                "available": available,
                "below_reorder_point": below_reorder_point,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )
        if reorder_point is not UNSET:
            field_dict["reorder_point"] = reorder_point
        if last_movement_at is not UNSET:
            field_dict["last_movement_at"] = last_movement_at
        if sequence is not UNSET:
            field_dict["sequence"] = sequence
        if as_of is not UNSET:
            field_dict["as_of"] = as_of
        if source is not UNSET:
            field_dict["source"] = source
        if last_synced_at is not UNSET:
            field_dict["last_synced_at"] = last_synced_at
        if freshness is not UNSET:
            field_dict["freshness"] = freshness

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.stock_source import StockSource

        d = dict(src_dict)
        id = d.pop("id")

        object_ = cast(Literal["stock_item"], d.pop("object"))
        if object_ != "stock_item":
            raise ValueError(f"object must match const 'stock_item', got '{object_}'")

        location_id = d.pop("location_id")

        product_id = d.pop("product_id")

        unit = d.pop("unit")

        on_hand = d.pop("on_hand")

        reserved = d.pop("reserved")

        incoming = d.pop("incoming")

        quarantined = d.pop("quarantined")

        available = d.pop("available")

        below_reorder_point = d.pop("below_reorder_point")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        def _parse_reorder_point(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reorder_point = _parse_reorder_point(d.pop("reorder_point", UNSET))

        def _parse_last_movement_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_movement_at_type_0 = datetime.datetime.fromisoformat(data)

                return last_movement_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        last_movement_at = _parse_last_movement_at(d.pop("last_movement_at", UNSET))

        sequence = d.pop("sequence", UNSET)

        _as_of = d.pop("as_of", UNSET)
        as_of: datetime.datetime | Unset
        if isinstance(_as_of, Unset):
            as_of = UNSET
        else:
            as_of = datetime.datetime.fromisoformat(_as_of)

        _source = d.pop("source", UNSET)
        source: StockSource | Unset
        if isinstance(_source, Unset):
            source = UNSET
        else:
            source = StockSource.from_dict(_source)

        _last_synced_at = d.pop("last_synced_at", UNSET)
        last_synced_at: datetime.datetime | Unset
        if isinstance(_last_synced_at, Unset):
            last_synced_at = UNSET
        else:
            last_synced_at = datetime.datetime.fromisoformat(_last_synced_at)

        _freshness = d.pop("freshness", UNSET)
        freshness: StockItemFreshness | Unset
        if isinstance(_freshness, Unset):
            freshness = UNSET
        else:
            freshness = check_stock_item_freshness(_freshness)

        stock_item = cls(
            id=id,
            object_=object_,
            location_id=location_id,
            product_id=product_id,
            unit=unit,
            on_hand=on_hand,
            reserved=reserved,
            incoming=incoming,
            quarantined=quarantined,
            available=available,
            below_reorder_point=below_reorder_point,
            created_at=created_at,
            updated_at=updated_at,
            reorder_point=reorder_point,
            last_movement_at=last_movement_at,
            sequence=sequence,
            as_of=as_of,
            source=source,
            last_synced_at=last_synced_at,
            freshness=freshness,
        )

        stock_item.additional_properties = d
        return stock_item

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
