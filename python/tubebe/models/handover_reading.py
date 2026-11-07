# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.custodian_role import CustodianRole, check_custodian_role
from ..types import UNSET, Unset

T = TypeVar("T", bound="HandoverReading")


@_attrs_define
class HandoverReading:
    measured_at: datetime.datetime
    temperature_celsius: float | str
    """ A decimal number, as a string (preferred) or a JSON number (loggers often send numbers). """
    humidity_percent: float | str | Unset = UNSET
    """ A decimal number, as a string (preferred) or a JSON number (loggers often send numbers). """
    custodian_role: CustodianRole | Unset = UNSET
    """ Who holds the goods. importer, distributor and retailer (ADR-EXP-02) are accepted only on a consignment's
    onward events, while trace_onward_legs_enabled is on; device assignments and handover readings do not take them
    yet. """

    def to_dict(self) -> dict[str, Any]:
        measured_at = self.measured_at.isoformat()

        temperature_celsius: float | str
        temperature_celsius = self.temperature_celsius

        humidity_percent: float | str | Unset
        if isinstance(self.humidity_percent, Unset):
            humidity_percent = UNSET
        else:
            humidity_percent = self.humidity_percent

        custodian_role: str | Unset = UNSET
        if not isinstance(self.custodian_role, Unset):
            custodian_role = self.custodian_role

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "measured_at": measured_at,
                "temperature_celsius": temperature_celsius,
            }
        )
        if humidity_percent is not UNSET:
            field_dict["humidity_percent"] = humidity_percent
        if custodian_role is not UNSET:
            field_dict["custodian_role"] = custodian_role

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        measured_at = datetime.datetime.fromisoformat(d.pop("measured_at"))

        def _parse_temperature_celsius(data: object) -> float | str:
            return cast(float | str, data)

        temperature_celsius = _parse_temperature_celsius(d.pop("temperature_celsius"))

        def _parse_humidity_percent(data: object) -> float | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(float | str | Unset, data)

        humidity_percent = _parse_humidity_percent(d.pop("humidity_percent", UNSET))

        _custodian_role = d.pop("custodian_role", UNSET)
        custodian_role: CustodianRole | Unset
        if isinstance(_custodian_role, Unset):
            custodian_role = UNSET
        else:
            custodian_role = check_custodian_role(_custodian_role)

        handover_reading = cls(
            measured_at=measured_at,
            temperature_celsius=temperature_celsius,
            humidity_percent=humidity_percent,
            custodian_role=custodian_role,
        )

        return handover_reading
