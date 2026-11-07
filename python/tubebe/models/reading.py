# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.reading_position import ReadingPosition


T = TypeVar("T", bound="Reading")


@_attrs_define
class Reading:
    measured_at: datetime.datetime
    temperature_celsius: float | str
    """ A decimal number, as a string (preferred) or a JSON number (loggers often send numbers). """
    sequence: int | Unset = UNSET
    """ The device's counter: a re-sent reading is a duplicate. """
    humidity_percent: float | str | Unset = UNSET
    """ A decimal number, as a string (preferred) or a JSON number (loggers often send numbers). """
    light_lux: int | Unset = UNSET
    shock_g: float | str | Unset = UNSET
    """ A decimal number, as a string (preferred) or a JSON number (loggers often send numbers). """
    battery_percent: int | Unset = UNSET
    position: ReadingPosition | Unset = UNSET
    """ A GPS fix. It can identify a driver (C3), so it is kept 90 days and never shown to a buyer unless the
    exporter switches coarse position on for a share. """

    def to_dict(self) -> dict[str, Any]:
        measured_at = self.measured_at.isoformat()

        temperature_celsius: float | str
        temperature_celsius = self.temperature_celsius

        sequence = self.sequence

        humidity_percent: float | str | Unset
        if isinstance(self.humidity_percent, Unset):
            humidity_percent = UNSET
        else:
            humidity_percent = self.humidity_percent

        light_lux = self.light_lux

        shock_g: float | str | Unset
        if isinstance(self.shock_g, Unset):
            shock_g = UNSET
        else:
            shock_g = self.shock_g

        battery_percent = self.battery_percent

        position: dict[str, Any] | Unset = UNSET
        if not isinstance(self.position, Unset):
            position = self.position.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "measured_at": measured_at,
                "temperature_celsius": temperature_celsius,
            }
        )
        if sequence is not UNSET:
            field_dict["sequence"] = sequence
        if humidity_percent is not UNSET:
            field_dict["humidity_percent"] = humidity_percent
        if light_lux is not UNSET:
            field_dict["light_lux"] = light_lux
        if shock_g is not UNSET:
            field_dict["shock_g"] = shock_g
        if battery_percent is not UNSET:
            field_dict["battery_percent"] = battery_percent
        if position is not UNSET:
            field_dict["position"] = position

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.reading_position import ReadingPosition

        d = dict(src_dict)
        measured_at = datetime.datetime.fromisoformat(d.pop("measured_at"))

        def _parse_temperature_celsius(data: object) -> float | str:
            return cast(float | str, data)

        temperature_celsius = _parse_temperature_celsius(d.pop("temperature_celsius"))

        sequence = d.pop("sequence", UNSET)

        def _parse_humidity_percent(data: object) -> float | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(float | str | Unset, data)

        humidity_percent = _parse_humidity_percent(d.pop("humidity_percent", UNSET))

        light_lux = d.pop("light_lux", UNSET)

        def _parse_shock_g(data: object) -> float | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(float | str | Unset, data)

        shock_g = _parse_shock_g(d.pop("shock_g", UNSET))

        battery_percent = d.pop("battery_percent", UNSET)

        _position = d.pop("position", UNSET)
        position: ReadingPosition | Unset
        if isinstance(_position, Unset):
            position = UNSET
        else:
            position = ReadingPosition.from_dict(_position)

        reading = cls(
            measured_at=measured_at,
            temperature_celsius=temperature_celsius,
            sequence=sequence,
            humidity_percent=humidity_percent,
            light_lux=light_lux,
            shock_g=shock_g,
            battery_percent=battery_percent,
            position=position,
        )

        return reading
