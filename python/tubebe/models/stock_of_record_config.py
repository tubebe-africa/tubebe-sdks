# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.stock_of_record_config_system_type import (
    StockOfRecordConfigSystemType,
    check_stock_of_record_config_system_type,
)

if TYPE_CHECKING:
    from ..models.stock_of_record_config_drift_tolerance import (
        StockOfRecordConfigDriftTolerance,
    )


T = TypeVar("T", bound="StockOfRecordConfig")


@_attrs_define
class StockOfRecordConfig:
    """The effective configuration of an external stock of record, as its switch set it. null while Tubebe's ledger is the
    stock of record.

    """

    connection_id: str
    system: str
    """ The connection's display name. """
    system_type: StockOfRecordConfigSystemType
    effective_from: datetime.datetime
    effective_at: datetime.datetime
    """ When it took effect (the switch was completed). """
    staleness_threshold_minutes: int
    expected_sync_interval_minutes: int
    drift_tolerance: StockOfRecordConfigDriftTolerance
    switch_id: str
    set_by: str
    approved_by: None | str
    reason: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        connection_id = self.connection_id

        system = self.system

        system_type: str = self.system_type

        effective_from = self.effective_from.isoformat()

        effective_at = self.effective_at.isoformat()

        staleness_threshold_minutes = self.staleness_threshold_minutes

        expected_sync_interval_minutes = self.expected_sync_interval_minutes

        drift_tolerance = self.drift_tolerance.to_dict()

        switch_id = self.switch_id

        set_by = self.set_by

        approved_by: None | str
        approved_by = self.approved_by

        reason = self.reason

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "connection_id": connection_id,
                "system": system,
                "system_type": system_type,
                "effective_from": effective_from,
                "effective_at": effective_at,
                "staleness_threshold_minutes": staleness_threshold_minutes,
                "expected_sync_interval_minutes": expected_sync_interval_minutes,
                "drift_tolerance": drift_tolerance,
                "switch_id": switch_id,
                "set_by": set_by,
                "approved_by": approved_by,
                "reason": reason,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.stock_of_record_config_drift_tolerance import (
            StockOfRecordConfigDriftTolerance,
        )

        d = dict(src_dict)
        connection_id = d.pop("connection_id")

        system = d.pop("system")

        system_type = check_stock_of_record_config_system_type(d.pop("system_type"))

        effective_from = datetime.datetime.fromisoformat(d.pop("effective_from"))

        effective_at = datetime.datetime.fromisoformat(d.pop("effective_at"))

        staleness_threshold_minutes = d.pop("staleness_threshold_minutes")

        expected_sync_interval_minutes = d.pop("expected_sync_interval_minutes")

        drift_tolerance = StockOfRecordConfigDriftTolerance.from_dict(
            d.pop("drift_tolerance")
        )

        switch_id = d.pop("switch_id")

        set_by = d.pop("set_by")

        def _parse_approved_by(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        approved_by = _parse_approved_by(d.pop("approved_by"))

        reason = d.pop("reason")

        stock_of_record_config = cls(
            connection_id=connection_id,
            system=system,
            system_type=system_type,
            effective_from=effective_from,
            effective_at=effective_at,
            staleness_threshold_minutes=staleness_threshold_minutes,
            expected_sync_interval_minutes=expected_sync_interval_minutes,
            drift_tolerance=drift_tolerance,
            switch_id=switch_id,
            set_by=set_by,
            approved_by=approved_by,
            reason=reason,
        )

        stock_of_record_config.additional_properties = d
        return stock_of_record_config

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
