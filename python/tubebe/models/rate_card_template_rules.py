# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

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

from ..types import UNSET, Unset

T = TypeVar("T", bound="RateCardTemplateRules")


@_attrs_define
class RateCardTemplateRules:
    """The template's rules, every rate empty."""

    currency: Literal["KES"] | Unset = UNSET
    base_fee: None | Unset = UNSET
    per_km: None | Unset = UNSET
    per_minute: None | Unset = UNSET
    minimum_charge: None | Unset = UNSET
    weight_bands: list[Any] | Unset = UNSET
    weight_above: None | Unset = UNSET
    volume_bands: list[Any] | Unset = UNSET
    volume_above: None | Unset = UNSET
    extra_drop_fee: None | Unset = UNSET
    waiting: None | Unset = UNSET
    night_surcharge: None | Unset = UNSET
    weekend_surcharge_percent: None | Unset = UNSET
    fuel_adjustment: None | Unset = UNSET
    rounding: None | Unset = UNSET
    time_zone: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        currency = self.currency

        base_fee = self.base_fee

        per_km = self.per_km

        per_minute = self.per_minute

        minimum_charge = self.minimum_charge

        weight_bands: list[Any] | Unset = UNSET
        if not isinstance(self.weight_bands, Unset):
            weight_bands = self.weight_bands

        weight_above = self.weight_above

        volume_bands: list[Any] | Unset = UNSET
        if not isinstance(self.volume_bands, Unset):
            volume_bands = self.volume_bands

        volume_above = self.volume_above

        extra_drop_fee = self.extra_drop_fee

        waiting = self.waiting

        night_surcharge = self.night_surcharge

        weekend_surcharge_percent = self.weekend_surcharge_percent

        fuel_adjustment = self.fuel_adjustment

        rounding = self.rounding

        time_zone = self.time_zone

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if currency is not UNSET:
            field_dict["currency"] = currency
        if base_fee is not UNSET:
            field_dict["base_fee"] = base_fee
        if per_km is not UNSET:
            field_dict["per_km"] = per_km
        if per_minute is not UNSET:
            field_dict["per_minute"] = per_minute
        if minimum_charge is not UNSET:
            field_dict["minimum_charge"] = minimum_charge
        if weight_bands is not UNSET:
            field_dict["weight_bands"] = weight_bands
        if weight_above is not UNSET:
            field_dict["weight_above"] = weight_above
        if volume_bands is not UNSET:
            field_dict["volume_bands"] = volume_bands
        if volume_above is not UNSET:
            field_dict["volume_above"] = volume_above
        if extra_drop_fee is not UNSET:
            field_dict["extra_drop_fee"] = extra_drop_fee
        if waiting is not UNSET:
            field_dict["waiting"] = waiting
        if night_surcharge is not UNSET:
            field_dict["night_surcharge"] = night_surcharge
        if weekend_surcharge_percent is not UNSET:
            field_dict["weekend_surcharge_percent"] = weekend_surcharge_percent
        if fuel_adjustment is not UNSET:
            field_dict["fuel_adjustment"] = fuel_adjustment
        if rounding is not UNSET:
            field_dict["rounding"] = rounding
        if time_zone is not UNSET:
            field_dict["time_zone"] = time_zone

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        currency = cast(Literal["KES"] | Unset, d.pop("currency", UNSET))
        if currency != "KES" and not isinstance(currency, Unset):
            raise ValueError(f"currency must match const 'KES', got '{currency}'")

        base_fee = d.pop("base_fee", UNSET)

        per_km = d.pop("per_km", UNSET)

        per_minute = d.pop("per_minute", UNSET)

        minimum_charge = d.pop("minimum_charge", UNSET)

        weight_bands = cast(list[Any], d.pop("weight_bands", UNSET))

        weight_above = d.pop("weight_above", UNSET)

        volume_bands = cast(list[Any], d.pop("volume_bands", UNSET))

        volume_above = d.pop("volume_above", UNSET)

        extra_drop_fee = d.pop("extra_drop_fee", UNSET)

        waiting = d.pop("waiting", UNSET)

        night_surcharge = d.pop("night_surcharge", UNSET)

        weekend_surcharge_percent = d.pop("weekend_surcharge_percent", UNSET)

        fuel_adjustment = d.pop("fuel_adjustment", UNSET)

        rounding = d.pop("rounding", UNSET)

        time_zone = d.pop("time_zone", UNSET)

        rate_card_template_rules = cls(
            currency=currency,
            base_fee=base_fee,
            per_km=per_km,
            per_minute=per_minute,
            minimum_charge=minimum_charge,
            weight_bands=weight_bands,
            weight_above=weight_above,
            volume_bands=volume_bands,
            volume_above=volume_above,
            extra_drop_fee=extra_drop_fee,
            waiting=waiting,
            night_surcharge=night_surcharge,
            weekend_surcharge_percent=weekend_surcharge_percent,
            fuel_adjustment=fuel_adjustment,
            rounding=rounding,
            time_zone=time_zone,
        )

        rate_card_template_rules.additional_properties = d
        return rate_card_template_rules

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
