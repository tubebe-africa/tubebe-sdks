# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.connection_capabilities_measured_windows_item_window import (
    ConnectionCapabilitiesMeasuredWindowsItemWindow,
    check_connection_capabilities_measured_windows_item_window,
)

T = TypeVar("T", bound="ConnectionCapabilitiesMeasuredWindowsItem")


@_attrs_define
class ConnectionCapabilitiesMeasuredWindowsItem:
    window: ConnectionCapabilitiesMeasuredWindowsItemWindow
    reports: int
    failed: int
    uptime: float | None
    """ From 0 to 1; null below min_sample reports. """
    latency_samples: int
    latency_p50_ms: int | None
    latency_p95_ms: int | None
    sufficient: bool
    """ The window holds at least min_sample reports. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        window: str = self.window

        reports = self.reports

        failed = self.failed

        uptime: float | None
        uptime = self.uptime

        latency_samples = self.latency_samples

        latency_p50_ms: int | None
        latency_p50_ms = self.latency_p50_ms

        latency_p95_ms: int | None
        latency_p95_ms = self.latency_p95_ms

        sufficient = self.sufficient

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "window": window,
                "reports": reports,
                "failed": failed,
                "uptime": uptime,
                "latency_samples": latency_samples,
                "latency_p50_ms": latency_p50_ms,
                "latency_p95_ms": latency_p95_ms,
                "sufficient": sufficient,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        window = check_connection_capabilities_measured_windows_item_window(
            d.pop("window")
        )

        reports = d.pop("reports")

        failed = d.pop("failed")

        def _parse_uptime(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        uptime = _parse_uptime(d.pop("uptime"))

        latency_samples = d.pop("latency_samples")

        def _parse_latency_p50_ms(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        latency_p50_ms = _parse_latency_p50_ms(d.pop("latency_p50_ms"))

        def _parse_latency_p95_ms(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        latency_p95_ms = _parse_latency_p95_ms(d.pop("latency_p95_ms"))

        sufficient = d.pop("sufficient")

        connection_capabilities_measured_windows_item = cls(
            window=window,
            reports=reports,
            failed=failed,
            uptime=uptime,
            latency_samples=latency_samples,
            latency_p50_ms=latency_p50_ms,
            latency_p95_ms=latency_p95_ms,
            sufficient=sufficient,
        )

        connection_capabilities_measured_windows_item.additional_properties = d
        return connection_capabilities_measured_windows_item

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
