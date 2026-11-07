# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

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

from ..models.lot_genealogy_direction import (
    LotGenealogyDirection,
    check_lot_genealogy_direction,
)

if TYPE_CHECKING:
    from ..models.lot_genealogy_links_item import LotGenealogyLinksItem
    from ..models.lot_genealogy_lots_item import LotGenealogyLotsItem


T = TypeVar("T", bound="LotGenealogy")


@_attrs_define
class LotGenealogy:
    object_: Literal["lot_genealogy"]
    lot_id: str
    direction: LotGenealogyDirection
    lots: list[LotGenealogyLotsItem]
    links: list[LotGenealogyLinksItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_

        lot_id = self.lot_id

        direction: str = self.direction

        lots = []
        for lots_item_data in self.lots:
            lots_item = lots_item_data.to_dict()
            lots.append(lots_item)

        links = []
        for links_item_data in self.links:
            links_item = links_item_data.to_dict()
            links.append(links_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "lot_id": lot_id,
                "direction": direction,
                "lots": lots,
                "links": links,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.lot_genealogy_links_item import (
            LotGenealogyLinksItem,
        )
        from ..models.lot_genealogy_lots_item import (
            LotGenealogyLotsItem,
        )

        d = dict(src_dict)
        object_ = cast(Literal["lot_genealogy"], d.pop("object"))
        if object_ != "lot_genealogy":
            raise ValueError(
                f"object must match const 'lot_genealogy', got '{object_}'"
            )

        lot_id = d.pop("lot_id")

        direction = check_lot_genealogy_direction(d.pop("direction"))

        lots = []
        _lots = d.pop("lots")
        for lots_item_data in _lots:
            lots_item = LotGenealogyLotsItem.from_dict(lots_item_data)

            lots.append(lots_item)

        links = []
        _links = d.pop("links")
        for links_item_data in _links:
            links_item = LotGenealogyLinksItem.from_dict(links_item_data)

            links.append(links_item)

        lot_genealogy = cls(
            object_=object_,
            lot_id=lot_id,
            direction=direction,
            lots=lots,
            links=links,
        )

        lot_genealogy.additional_properties = d
        return lot_genealogy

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
