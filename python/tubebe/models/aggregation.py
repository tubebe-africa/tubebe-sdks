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

from ..models.aggregation_action import AggregationAction, check_aggregation_action
from ..types import UNSET, Unset

T = TypeVar("T", bound="Aggregation")


@_attrs_define
class Aggregation:
    id: str
    object_: Literal["aggregation"]
    parent_sscc: str
    action: AggregationAction
    children: int
    occurred_at: datetime.datetime
    consignment_id: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        object_ = self.object_

        parent_sscc = self.parent_sscc

        action: str = self.action

        children = self.children

        occurred_at = self.occurred_at.isoformat()

        consignment_id: None | str | Unset
        if isinstance(self.consignment_id, Unset):
            consignment_id = UNSET
        else:
            consignment_id = self.consignment_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "object": object_,
                "parent_sscc": parent_sscc,
                "action": action,
                "children": children,
                "occurred_at": occurred_at,
            }
        )
        if consignment_id is not UNSET:
            field_dict["consignment_id"] = consignment_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        object_ = cast(Literal["aggregation"], d.pop("object"))
        if object_ != "aggregation":
            raise ValueError(f"object must match const 'aggregation', got '{object_}'")

        parent_sscc = d.pop("parent_sscc")

        action = check_aggregation_action(d.pop("action"))

        children = d.pop("children")

        occurred_at = datetime.datetime.fromisoformat(d.pop("occurred_at"))

        def _parse_consignment_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        consignment_id = _parse_consignment_id(d.pop("consignment_id", UNSET))

        aggregation = cls(
            id=id,
            object_=object_,
            parent_sscc=parent_sscc,
            action=action,
            children=children,
            occurred_at=occurred_at,
            consignment_id=consignment_id,
        )

        aggregation.additional_properties = d
        return aggregation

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
