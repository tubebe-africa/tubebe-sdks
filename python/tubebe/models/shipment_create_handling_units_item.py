# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.unit_content import UnitContent


T = TypeVar("T", bound="ShipmentCreateHandlingUnitsItem")


@_attrs_define
class ShipmentCreateHandlingUnitsItem:
    sscc: str
    """ GS1 SSCC; the check digit is verified. """
    package_unit: str | Unset = UNSET
    """ UN/ECE Recommendation 21 code, e.g. PX pallet, CT carton. """
    contents: list[UnitContent] | Unset = UNSET
    """ Quantities of the shipment lines in this unit. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        sscc = self.sscc

        package_unit = self.package_unit

        contents: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.contents, Unset):
            contents = []
            for contents_item_data in self.contents:
                contents_item = contents_item_data.to_dict()
                contents.append(contents_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "sscc": sscc,
            }
        )
        if package_unit is not UNSET:
            field_dict["package_unit"] = package_unit
        if contents is not UNSET:
            field_dict["contents"] = contents

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.unit_content import UnitContent

        d = dict(src_dict)
        sscc = d.pop("sscc")

        package_unit = d.pop("package_unit", UNSET)

        _contents = d.pop("contents", UNSET)
        contents: list[UnitContent] | Unset = UNSET
        if _contents is not UNSET:
            contents = []
            for contents_item_data in _contents:
                contents_item = UnitContent.from_dict(contents_item_data)

                contents.append(contents_item)

        shipment_create_handling_units_item = cls(
            sscc=sscc,
            package_unit=package_unit,
            contents=contents,
        )

        shipment_create_handling_units_item.additional_properties = d
        return shipment_create_handling_units_item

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
