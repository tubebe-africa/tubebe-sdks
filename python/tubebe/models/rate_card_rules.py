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
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.fuel_adjustment import FuelAdjustment
    from ..models.money import Money
    from ..models.night_surcharge import NightSurcharge
    from ..models.rounding import Rounding
    from ..models.volume_above import VolumeAbove
    from ..models.volume_band import VolumeBand
    from ..models.waiting import Waiting
    from ..models.weight_above import WeightAbove
    from ..models.weight_band import WeightBand


T = TypeVar("T", bound="RateCardRules")


@_attrs_define
class RateCardRules:
    """The rules of one rate card version, all set by the carrier. Every amount is in KES with at most two decimals and
    never negative. A component that is null (or an empty band list) is not charged. Prices are VAT exclusive: VAT at
    the standard rate is added only when the carrier is VAT-registered.

    """

    base_fee: Money
    """ A monetary amount. `amount` is a decimal string, never a float. """
    per_km: Money
    """ A monetary amount. `amount` is a decimal string, never a float. """
    minimum_charge: Money
    """ A monetary amount. `amount` is a decimal string, never a float. """
    rounding: Rounding
    """ The subtotal (before VAT) is rounded to a multiple of the increment, in KES. """
    currency: Literal["KES"] | Unset = UNSET
    per_minute: Money | None | Unset = UNSET
    """ Per minute of the estimated driving time. """
    weight_bands: list[WeightBand] | Unset = UNSET
    weight_above: None | Unset | WeightAbove = UNSET
    volume_bands: list[VolumeBand] | Unset = UNSET
    volume_above: None | Unset | VolumeAbove = UNSET
    extra_drop_fee: Money | None | Unset = UNSET
    """ Per drop after the first. """
    waiting: None | Unset | Waiting = UNSET
    night_surcharge: NightSurcharge | None | Unset = UNSET
    weekend_surcharge_percent: None | str | Unset = UNSET
    """ A percent of the charge when the pickup is on a Saturday or Sunday (local time), 0 to 100. """
    fuel_adjustment: FuelAdjustment | None | Unset = UNSET
    time_zone: str | Unset = UNSET
    """ IANA time zone of the night and weekend rules. Default Africa/Nairobi. """

    def to_dict(self) -> dict[str, Any]:
        from ..models.fuel_adjustment import FuelAdjustment
        from ..models.money import Money
        from ..models.night_surcharge import NightSurcharge
        from ..models.volume_above import VolumeAbove
        from ..models.waiting import Waiting
        from ..models.weight_above import WeightAbove

        base_fee = self.base_fee.to_dict()

        per_km = self.per_km.to_dict()

        minimum_charge = self.minimum_charge.to_dict()

        rounding = self.rounding.to_dict()

        currency = self.currency

        per_minute: dict[str, Any] | None | Unset
        if isinstance(self.per_minute, Unset):
            per_minute = UNSET
        elif isinstance(self.per_minute, Money):
            per_minute = self.per_minute.to_dict()
        else:
            per_minute = self.per_minute

        weight_bands: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.weight_bands, Unset):
            weight_bands = []
            for weight_bands_item_data in self.weight_bands:
                weight_bands_item = weight_bands_item_data.to_dict()
                weight_bands.append(weight_bands_item)

        weight_above: dict[str, Any] | None | Unset
        if isinstance(self.weight_above, Unset):
            weight_above = UNSET
        elif isinstance(self.weight_above, WeightAbove):
            weight_above = self.weight_above.to_dict()
        else:
            weight_above = self.weight_above

        volume_bands: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.volume_bands, Unset):
            volume_bands = []
            for volume_bands_item_data in self.volume_bands:
                volume_bands_item = volume_bands_item_data.to_dict()
                volume_bands.append(volume_bands_item)

        volume_above: dict[str, Any] | None | Unset
        if isinstance(self.volume_above, Unset):
            volume_above = UNSET
        elif isinstance(self.volume_above, VolumeAbove):
            volume_above = self.volume_above.to_dict()
        else:
            volume_above = self.volume_above

        extra_drop_fee: dict[str, Any] | None | Unset
        if isinstance(self.extra_drop_fee, Unset):
            extra_drop_fee = UNSET
        elif isinstance(self.extra_drop_fee, Money):
            extra_drop_fee = self.extra_drop_fee.to_dict()
        else:
            extra_drop_fee = self.extra_drop_fee

        waiting: dict[str, Any] | None | Unset
        if isinstance(self.waiting, Unset):
            waiting = UNSET
        elif isinstance(self.waiting, Waiting):
            waiting = self.waiting.to_dict()
        else:
            waiting = self.waiting

        night_surcharge: dict[str, Any] | None | Unset
        if isinstance(self.night_surcharge, Unset):
            night_surcharge = UNSET
        elif isinstance(self.night_surcharge, NightSurcharge):
            night_surcharge = self.night_surcharge.to_dict()
        else:
            night_surcharge = self.night_surcharge

        weekend_surcharge_percent: None | str | Unset
        if isinstance(self.weekend_surcharge_percent, Unset):
            weekend_surcharge_percent = UNSET
        else:
            weekend_surcharge_percent = self.weekend_surcharge_percent

        fuel_adjustment: dict[str, Any] | None | Unset
        if isinstance(self.fuel_adjustment, Unset):
            fuel_adjustment = UNSET
        elif isinstance(self.fuel_adjustment, FuelAdjustment):
            fuel_adjustment = self.fuel_adjustment.to_dict()
        else:
            fuel_adjustment = self.fuel_adjustment

        time_zone = self.time_zone

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "base_fee": base_fee,
                "per_km": per_km,
                "minimum_charge": minimum_charge,
                "rounding": rounding,
            }
        )
        if currency is not UNSET:
            field_dict["currency"] = currency
        if per_minute is not UNSET:
            field_dict["per_minute"] = per_minute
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
        if time_zone is not UNSET:
            field_dict["time_zone"] = time_zone

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.fuel_adjustment import FuelAdjustment
        from ..models.money import Money
        from ..models.night_surcharge import NightSurcharge
        from ..models.rounding import Rounding
        from ..models.volume_above import VolumeAbove
        from ..models.volume_band import VolumeBand
        from ..models.waiting import Waiting
        from ..models.weight_above import WeightAbove
        from ..models.weight_band import WeightBand

        d = dict(src_dict)
        base_fee = Money.from_dict(d.pop("base_fee"))

        per_km = Money.from_dict(d.pop("per_km"))

        minimum_charge = Money.from_dict(d.pop("minimum_charge"))

        rounding = Rounding.from_dict(d.pop("rounding"))

        currency = cast(Literal["KES"] | Unset, d.pop("currency", UNSET))
        if currency != "KES" and not isinstance(currency, Unset):
            raise ValueError(f"currency must match const 'KES', got '{currency}'")

        def _parse_per_minute(data: object) -> Money | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                per_minute_type_0 = Money.from_dict(data)

                return per_minute_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Money | None | Unset, data)

        per_minute = _parse_per_minute(d.pop("per_minute", UNSET))

        _weight_bands = d.pop("weight_bands", UNSET)
        weight_bands: list[WeightBand] | Unset = UNSET
        if _weight_bands is not UNSET:
            weight_bands = []
            for weight_bands_item_data in _weight_bands:
                weight_bands_item = WeightBand.from_dict(weight_bands_item_data)

                weight_bands.append(weight_bands_item)

        def _parse_weight_above(data: object) -> None | Unset | WeightAbove:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                weight_above_type_0 = WeightAbove.from_dict(data)

                return weight_above_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | WeightAbove, data)

        weight_above = _parse_weight_above(d.pop("weight_above", UNSET))

        _volume_bands = d.pop("volume_bands", UNSET)
        volume_bands: list[VolumeBand] | Unset = UNSET
        if _volume_bands is not UNSET:
            volume_bands = []
            for volume_bands_item_data in _volume_bands:
                volume_bands_item = VolumeBand.from_dict(volume_bands_item_data)

                volume_bands.append(volume_bands_item)

        def _parse_volume_above(data: object) -> None | Unset | VolumeAbove:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                volume_above_type_0 = VolumeAbove.from_dict(data)

                return volume_above_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | VolumeAbove, data)

        volume_above = _parse_volume_above(d.pop("volume_above", UNSET))

        def _parse_extra_drop_fee(data: object) -> Money | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                extra_drop_fee_type_0 = Money.from_dict(data)

                return extra_drop_fee_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Money | None | Unset, data)

        extra_drop_fee = _parse_extra_drop_fee(d.pop("extra_drop_fee", UNSET))

        def _parse_waiting(data: object) -> None | Unset | Waiting:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                waiting_type_0 = Waiting.from_dict(data)

                return waiting_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | Waiting, data)

        waiting = _parse_waiting(d.pop("waiting", UNSET))

        def _parse_night_surcharge(data: object) -> NightSurcharge | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                night_surcharge_type_0 = NightSurcharge.from_dict(data)

                return night_surcharge_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(NightSurcharge | None | Unset, data)

        night_surcharge = _parse_night_surcharge(d.pop("night_surcharge", UNSET))

        def _parse_weekend_surcharge_percent(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        weekend_surcharge_percent = _parse_weekend_surcharge_percent(
            d.pop("weekend_surcharge_percent", UNSET)
        )

        def _parse_fuel_adjustment(data: object) -> FuelAdjustment | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                fuel_adjustment_type_0 = FuelAdjustment.from_dict(data)

                return fuel_adjustment_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(FuelAdjustment | None | Unset, data)

        fuel_adjustment = _parse_fuel_adjustment(d.pop("fuel_adjustment", UNSET))

        time_zone = d.pop("time_zone", UNSET)

        rate_card_rules = cls(
            base_fee=base_fee,
            per_km=per_km,
            minimum_charge=minimum_charge,
            rounding=rounding,
            currency=currency,
            per_minute=per_minute,
            weight_bands=weight_bands,
            weight_above=weight_above,
            volume_bands=volume_bands,
            volume_above=volume_above,
            extra_drop_fee=extra_drop_fee,
            waiting=waiting,
            night_surcharge=night_surcharge,
            weekend_surcharge_percent=weekend_surcharge_percent,
            fuel_adjustment=fuel_adjustment,
            time_zone=time_zone,
        )

        return rate_card_rules
