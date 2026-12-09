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
    from ..models.handling_unit_2_totals_by_lot_item import HandlingUnit2TotalsByLotItem


T = TypeVar("T", bound="HandlingUnit2Totals")


@_attrs_define
class HandlingUnit2Totals:
    serials: int | Unset = UNSET
    handling_units: int | Unset = UNSET
    by_lot: list[HandlingUnit2TotalsByLotItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        serials = self.serials

        handling_units = self.handling_units

        by_lot: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.by_lot, Unset):
            by_lot = []
            for by_lot_item_data in self.by_lot:
                by_lot_item = by_lot_item_data.to_dict()
                by_lot.append(by_lot_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if serials is not UNSET:
            field_dict["serials"] = serials
        if handling_units is not UNSET:
            field_dict["handling_units"] = handling_units
        if by_lot is not UNSET:
            field_dict["by_lot"] = by_lot

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.handling_unit_2_totals_by_lot_item import (
            HandlingUnit2TotalsByLotItem,
        )

        d = dict(src_dict)
        serials = d.pop("serials", UNSET)

        handling_units = d.pop("handling_units", UNSET)

        _by_lot = d.pop("by_lot", UNSET)
        by_lot: list[HandlingUnit2TotalsByLotItem] | Unset = UNSET
        if _by_lot is not UNSET:
            by_lot = []
            for by_lot_item_data in _by_lot:
                by_lot_item = HandlingUnit2TotalsByLotItem.from_dict(by_lot_item_data)

                by_lot.append(by_lot_item)

        handling_unit_2_totals = cls(
            serials=serials,
            handling_units=handling_units,
            by_lot=by_lot,
        )

        handling_unit_2_totals.additional_properties = d
        return handling_unit_2_totals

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
