# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.aggregation_create_action import (
    AggregationCreateAction,
    check_aggregation_create_action,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.aggregation_create_children_item import AggregationCreateChildrenItem


T = TypeVar("T", bound="AggregationCreate")


@_attrs_define
class AggregationCreate:
    parent_sscc: str
    action: AggregationCreateAction
    children: list[AggregationCreateChildrenItem]
    occurred_at: datetime.datetime | Unset = UNSET
    consignment_id: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        parent_sscc = self.parent_sscc

        action: str = self.action

        children = []
        for children_item_data in self.children:
            children_item = children_item_data.to_dict()
            children.append(children_item)

        occurred_at: str | Unset = UNSET
        if not isinstance(self.occurred_at, Unset):
            occurred_at = self.occurred_at.isoformat()

        consignment_id = self.consignment_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "parent_sscc": parent_sscc,
                "action": action,
                "children": children,
            }
        )
        if occurred_at is not UNSET:
            field_dict["occurred_at"] = occurred_at
        if consignment_id is not UNSET:
            field_dict["consignment_id"] = consignment_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.aggregation_create_children_item import (
            AggregationCreateChildrenItem,
        )

        d = dict(src_dict)
        parent_sscc = d.pop("parent_sscc")

        action = check_aggregation_create_action(d.pop("action"))

        children = []
        _children = d.pop("children")
        for children_item_data in _children:
            children_item = AggregationCreateChildrenItem.from_dict(children_item_data)

            children.append(children_item)

        _occurred_at = d.pop("occurred_at", UNSET)
        occurred_at: datetime.datetime | Unset
        if isinstance(_occurred_at, Unset):
            occurred_at = UNSET
        else:
            occurred_at = datetime.datetime.fromisoformat(_occurred_at)

        consignment_id = d.pop("consignment_id", UNSET)

        aggregation_create = cls(
            parent_sscc=parent_sscc,
            action=action,
            children=children,
            occurred_at=occurred_at,
            consignment_id=consignment_id,
        )

        return aggregation_create
