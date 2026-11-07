# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.shared_consignment_cold_chain_status import (
    SharedConsignmentColdChainStatus,
    check_shared_consignment_cold_chain_status,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.shared_consignment_cold_chain_profile import (
        SharedConsignmentColdChainProfile,
    )


T = TypeVar("T", bound="SharedConsignmentColdChain")


@_attrs_define
class SharedConsignmentColdChain:
    profile: SharedConsignmentColdChainProfile | Unset = UNSET
    readings: int | Unset = UNSET
    in_range: int | Unset = UNSET
    time_in_range_percent: str | Unset = UNSET
    min_celsius: str | Unset = UNSET
    max_celsius: str | Unset = UNSET
    mean_celsius: str | Unset = UNSET
    mkt_celsius: str | Unset = UNSET
    first_reading_at: datetime.datetime | Unset = UNSET
    last_reading_at: datetime.datetime | Unset = UNSET
    excursions: int | Unset = UNSET
    excursion_minutes: int | Unset = UNSET
    open_alerts: int | Unset = UNSET
    status: SharedConsignmentColdChainStatus | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        profile: dict[str, Any] | Unset = UNSET
        if not isinstance(self.profile, Unset):
            profile = self.profile.to_dict()

        readings = self.readings

        in_range = self.in_range

        time_in_range_percent = self.time_in_range_percent

        min_celsius = self.min_celsius

        max_celsius = self.max_celsius

        mean_celsius = self.mean_celsius

        mkt_celsius = self.mkt_celsius

        first_reading_at: str | Unset = UNSET
        if not isinstance(self.first_reading_at, Unset):
            first_reading_at = self.first_reading_at.isoformat()

        last_reading_at: str | Unset = UNSET
        if not isinstance(self.last_reading_at, Unset):
            last_reading_at = self.last_reading_at.isoformat()

        excursions = self.excursions

        excursion_minutes = self.excursion_minutes

        open_alerts = self.open_alerts

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if profile is not UNSET:
            field_dict["profile"] = profile
        if readings is not UNSET:
            field_dict["readings"] = readings
        if in_range is not UNSET:
            field_dict["in_range"] = in_range
        if time_in_range_percent is not UNSET:
            field_dict["time_in_range_percent"] = time_in_range_percent
        if min_celsius is not UNSET:
            field_dict["min_celsius"] = min_celsius
        if max_celsius is not UNSET:
            field_dict["max_celsius"] = max_celsius
        if mean_celsius is not UNSET:
            field_dict["mean_celsius"] = mean_celsius
        if mkt_celsius is not UNSET:
            field_dict["mkt_celsius"] = mkt_celsius
        if first_reading_at is not UNSET:
            field_dict["first_reading_at"] = first_reading_at
        if last_reading_at is not UNSET:
            field_dict["last_reading_at"] = last_reading_at
        if excursions is not UNSET:
            field_dict["excursions"] = excursions
        if excursion_minutes is not UNSET:
            field_dict["excursion_minutes"] = excursion_minutes
        if open_alerts is not UNSET:
            field_dict["open_alerts"] = open_alerts
        if status is not UNSET:
            field_dict["status"] = status

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.shared_consignment_cold_chain_profile import (
            SharedConsignmentColdChainProfile,
        )

        d = dict(src_dict)
        _profile = d.pop("profile", UNSET)
        profile: SharedConsignmentColdChainProfile | Unset
        if isinstance(_profile, Unset):
            profile = UNSET
        else:
            profile = SharedConsignmentColdChainProfile.from_dict(_profile)

        readings = d.pop("readings", UNSET)

        in_range = d.pop("in_range", UNSET)

        time_in_range_percent = d.pop("time_in_range_percent", UNSET)

        min_celsius = d.pop("min_celsius", UNSET)

        max_celsius = d.pop("max_celsius", UNSET)

        mean_celsius = d.pop("mean_celsius", UNSET)

        mkt_celsius = d.pop("mkt_celsius", UNSET)

        _first_reading_at = d.pop("first_reading_at", UNSET)
        first_reading_at: datetime.datetime | Unset
        if isinstance(_first_reading_at, Unset):
            first_reading_at = UNSET
        else:
            first_reading_at = datetime.datetime.fromisoformat(_first_reading_at)

        _last_reading_at = d.pop("last_reading_at", UNSET)
        last_reading_at: datetime.datetime | Unset
        if isinstance(_last_reading_at, Unset):
            last_reading_at = UNSET
        else:
            last_reading_at = datetime.datetime.fromisoformat(_last_reading_at)

        excursions = d.pop("excursions", UNSET)

        excursion_minutes = d.pop("excursion_minutes", UNSET)

        open_alerts = d.pop("open_alerts", UNSET)

        _status = d.pop("status", UNSET)
        status: SharedConsignmentColdChainStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = check_shared_consignment_cold_chain_status(_status)

        shared_consignment_cold_chain = cls(
            profile=profile,
            readings=readings,
            in_range=in_range,
            time_in_range_percent=time_in_range_percent,
            min_celsius=min_celsius,
            max_celsius=max_celsius,
            mean_celsius=mean_celsius,
            mkt_celsius=mkt_celsius,
            first_reading_at=first_reading_at,
            last_reading_at=last_reading_at,
            excursions=excursions,
            excursion_minutes=excursion_minutes,
            open_alerts=open_alerts,
            status=status,
        )

        return shared_consignment_cold_chain
