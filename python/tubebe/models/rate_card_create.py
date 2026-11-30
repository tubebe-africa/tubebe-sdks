# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.vehicle_type import VehicleType, check_vehicle_type
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.rate_card_rules import RateCardRules


T = TypeVar("T", bound="RateCardCreate")


@_attrs_define
class RateCardCreate:
    name: str
    vehicle_type: VehicleType
    """ The vehicle a rate card is for. Clients must tolerate new values. """
    rules: RateCardRules
    """ The rules of one rate card version, all set by the carrier. Every amount is in KES with at most two decimals
    and never negative. A component that is null (or an empty band list) is not charged. Prices are VAT exclusive:
    VAT at the standard rate is added only when the carrier is VAT-registered. """
    notes: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        vehicle_type: str = self.vehicle_type

        rules = self.rules.to_dict()

        notes = self.notes

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
                "vehicle_type": vehicle_type,
                "rules": rules,
            }
        )
        if notes is not UNSET:
            field_dict["notes"] = notes

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.rate_card_rules import RateCardRules

        d = dict(src_dict)
        name = d.pop("name")

        vehicle_type = check_vehicle_type(d.pop("vehicle_type"))

        rules = RateCardRules.from_dict(d.pop("rules"))

        notes = d.pop("notes", UNSET)

        rate_card_create = cls(
            name=name,
            vehicle_type=vehicle_type,
            rules=rules,
            notes=notes,
        )

        return rate_card_create
