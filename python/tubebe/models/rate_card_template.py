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

from ..models.vehicle_type import VehicleType, check_vehicle_type
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.rate_card_template_rules import RateCardTemplateRules


T = TypeVar("T", bound="RateCardTemplate")


@_attrs_define
class RateCardTemplate:
    """An empty rate card. Tubebe never suggests, seeds or compares a rate; every value is the carrier's own."""

    object_: Literal["rate_card_template"]
    vehicle_types: list[VehicleType]
    rules: RateCardTemplateRules
    """ The template's rules, every rate empty. """
    rounding_increments: list[str] | Unset = UNSET
    rounding_modes: list[str] | Unset = UNSET
    note: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_

        vehicle_types = []
        for vehicle_types_item_data in self.vehicle_types:
            vehicle_types_item: str = vehicle_types_item_data
            vehicle_types.append(vehicle_types_item)

        rules = self.rules.to_dict()

        rounding_increments: list[str] | Unset = UNSET
        if not isinstance(self.rounding_increments, Unset):
            rounding_increments = self.rounding_increments

        rounding_modes: list[str] | Unset = UNSET
        if not isinstance(self.rounding_modes, Unset):
            rounding_modes = self.rounding_modes

        note = self.note

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "vehicle_types": vehicle_types,
                "rules": rules,
            }
        )
        if rounding_increments is not UNSET:
            field_dict["rounding_increments"] = rounding_increments
        if rounding_modes is not UNSET:
            field_dict["rounding_modes"] = rounding_modes
        if note is not UNSET:
            field_dict["note"] = note

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.rate_card_template_rules import (
            RateCardTemplateRules,
        )

        d = dict(src_dict)
        object_ = cast(Literal["rate_card_template"], d.pop("object"))
        if object_ != "rate_card_template":
            raise ValueError(
                f"object must match const 'rate_card_template', got '{object_}'"
            )

        vehicle_types = []
        _vehicle_types = d.pop("vehicle_types")
        for vehicle_types_item_data in _vehicle_types:
            vehicle_types_item = check_vehicle_type(vehicle_types_item_data)

            vehicle_types.append(vehicle_types_item)

        rules = RateCardTemplateRules.from_dict(d.pop("rules"))

        rounding_increments = cast(list[str], d.pop("rounding_increments", UNSET))

        rounding_modes = cast(list[str], d.pop("rounding_modes", UNSET))

        note = d.pop("note", UNSET)

        rate_card_template = cls(
            object_=object_,
            vehicle_types=vehicle_types,
            rules=rules,
            rounding_increments=rounding_increments,
            rounding_modes=rounding_modes,
            note=note,
        )

        rate_card_template.additional_properties = d
        return rate_card_template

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
