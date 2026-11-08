# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.connection_capabilities_measured_source import (
    ConnectionCapabilitiesMeasuredSource,
    check_connection_capabilities_measured_source,
)

if TYPE_CHECKING:
    from ..models.connection_capabilities_measured_windows_item import (
        ConnectionCapabilitiesMeasuredWindowsItem,
    )


T = TypeVar("T", bound="ConnectionCapabilitiesMeasured")


@_attrs_define
class ConnectionCapabilitiesMeasured:
    source: ConnectionCapabilitiesMeasuredSource
    """ What the figures are computed from. Clients must tolerate new values. """
    min_sample: int
    windows: list[ConnectionCapabilitiesMeasuredWindowsItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        source: str = self.source

        min_sample = self.min_sample

        windows = []
        for windows_item_data in self.windows:
            windows_item = windows_item_data.to_dict()
            windows.append(windows_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "source": source,
                "min_sample": min_sample,
                "windows": windows,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.connection_capabilities_measured_windows_item import (
            ConnectionCapabilitiesMeasuredWindowsItem,
        )

        d = dict(src_dict)
        source = check_connection_capabilities_measured_source(d.pop("source"))

        min_sample = d.pop("min_sample")

        windows = []
        _windows = d.pop("windows")
        for windows_item_data in _windows:
            windows_item = ConnectionCapabilitiesMeasuredWindowsItem.from_dict(
                windows_item_data
            )

            windows.append(windows_item)

        connection_capabilities_measured = cls(
            source=source,
            min_sample=min_sample,
            windows=windows,
        )

        connection_capabilities_measured.additional_properties = d
        return connection_capabilities_measured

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
