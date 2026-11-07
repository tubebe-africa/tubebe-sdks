# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

T = TypeVar("T", bound="EntitlementsAreasItem")


@_attrs_define
class EntitlementsAreasItem:
    key: str
    """ Stable identifier; never renamed (the label may change). delivery is shown as Shipments and invoices as
    Invoices & payments. """
    name: str
    """ The label to show: the Experience Framework navigation names (p.15) where the area is a navigation item
    (Orders, Shipments, Inventory, Invoices & payments, Authenticity, Insights). """
    unlocked: bool
    unlocked_by: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        key = self.key

        name = self.name

        unlocked = self.unlocked

        unlocked_by = self.unlocked_by

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "key": key,
                "name": name,
                "unlocked": unlocked,
                "unlocked_by": unlocked_by,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        key = d.pop("key")

        name = d.pop("name")

        unlocked = d.pop("unlocked")

        unlocked_by = d.pop("unlocked_by")

        entitlements_areas_item = cls(
            key=key,
            name=name,
            unlocked=unlocked,
            unlocked_by=unlocked_by,
        )

        entitlements_areas_item.additional_properties = d
        return entitlements_areas_item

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
