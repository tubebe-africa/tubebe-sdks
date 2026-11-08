# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.stock_authority_switch_create_to import (
    StockAuthoritySwitchCreateTo,
    check_stock_authority_switch_create_to,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.drift_tolerance import DriftTolerance


T = TypeVar("T", bound="StockAuthoritySwitchCreate")


@_attrs_define
class StockAuthoritySwitchCreate:
    """To external: connection_id (an active connection of yours), staleness_threshold_minutes,
    expected_sync_interval_minutes and drift_tolerance are all required; there is no default. Back to tubebe: none of
    them is allowed. An outlet already external moves to another connection by switching back to Tubebe first.

    """

    to: StockAuthoritySwitchCreateTo
    effective_from: datetime.datetime
    """ Not in the past; at most 90 days ahead. """
    reason: str
    connection_id: str | Unset = UNSET
    staleness_threshold_minutes: int | Unset = UNSET
    expected_sync_interval_minutes: int | Unset = UNSET
    drift_tolerance: DriftTolerance | Unset = UNSET
    """ How far a count from the external system may differ from the synced ledger before external_drift is raised:
    within quantity, or within percent of the synced balance (either one given suffices). """

    def to_dict(self) -> dict[str, Any]:
        to: str = self.to

        effective_from = self.effective_from.isoformat()

        reason = self.reason

        connection_id = self.connection_id

        staleness_threshold_minutes = self.staleness_threshold_minutes

        expected_sync_interval_minutes = self.expected_sync_interval_minutes

        drift_tolerance: dict[str, Any] | Unset = UNSET
        if not isinstance(self.drift_tolerance, Unset):
            drift_tolerance = self.drift_tolerance.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "to": to,
                "effective_from": effective_from,
                "reason": reason,
            }
        )
        if connection_id is not UNSET:
            field_dict["connection_id"] = connection_id
        if staleness_threshold_minutes is not UNSET:
            field_dict["staleness_threshold_minutes"] = staleness_threshold_minutes
        if expected_sync_interval_minutes is not UNSET:
            field_dict["expected_sync_interval_minutes"] = (
                expected_sync_interval_minutes
            )
        if drift_tolerance is not UNSET:
            field_dict["drift_tolerance"] = drift_tolerance

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.drift_tolerance import DriftTolerance

        d = dict(src_dict)
        to = check_stock_authority_switch_create_to(d.pop("to"))

        effective_from = datetime.datetime.fromisoformat(d.pop("effective_from"))

        reason = d.pop("reason")

        connection_id = d.pop("connection_id", UNSET)

        staleness_threshold_minutes = d.pop("staleness_threshold_minutes", UNSET)

        expected_sync_interval_minutes = d.pop("expected_sync_interval_minutes", UNSET)

        _drift_tolerance = d.pop("drift_tolerance", UNSET)
        drift_tolerance: DriftTolerance | Unset
        if isinstance(_drift_tolerance, Unset):
            drift_tolerance = UNSET
        else:
            drift_tolerance = DriftTolerance.from_dict(_drift_tolerance)

        stock_authority_switch_create = cls(
            to=to,
            effective_from=effective_from,
            reason=reason,
            connection_id=connection_id,
            staleness_threshold_minutes=staleness_threshold_minutes,
            expected_sync_interval_minutes=expected_sync_interval_minutes,
            drift_tolerance=drift_tolerance,
        )

        return stock_authority_switch_create
