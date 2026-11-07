# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.shared_consignment_live_devices_item import (
        SharedConsignmentLiveDevicesItem,
    )
    from ..models.shared_consignment_live_open_alerts_item import (
        SharedConsignmentLiveOpenAlertsItem,
    )


T = TypeVar("T", bound="SharedConsignmentLive")


@_attrs_define
class SharedConsignmentLive:
    as_of: datetime.datetime | Unset = UNSET
    devices: list[SharedConsignmentLiveDevicesItem] | Unset = UNSET
    open_alerts: list[SharedConsignmentLiveOpenAlertsItem] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        as_of: str | Unset = UNSET
        if not isinstance(self.as_of, Unset):
            as_of = self.as_of.isoformat()

        devices: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.devices, Unset):
            devices = []
            for devices_item_data in self.devices:
                devices_item = devices_item_data.to_dict()
                devices.append(devices_item)

        open_alerts: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.open_alerts, Unset):
            open_alerts = []
            for open_alerts_item_data in self.open_alerts:
                open_alerts_item = open_alerts_item_data.to_dict()
                open_alerts.append(open_alerts_item)

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if as_of is not UNSET:
            field_dict["as_of"] = as_of
        if devices is not UNSET:
            field_dict["devices"] = devices
        if open_alerts is not UNSET:
            field_dict["open_alerts"] = open_alerts

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.shared_consignment_live_devices_item import (
            SharedConsignmentLiveDevicesItem,
        )
        from ..models.shared_consignment_live_open_alerts_item import (
            SharedConsignmentLiveOpenAlertsItem,
        )

        d = dict(src_dict)
        _as_of = d.pop("as_of", UNSET)
        as_of: datetime.datetime | Unset
        if isinstance(_as_of, Unset):
            as_of = UNSET
        else:
            as_of = datetime.datetime.fromisoformat(_as_of)

        _devices = d.pop("devices", UNSET)
        devices: list[SharedConsignmentLiveDevicesItem] | Unset = UNSET
        if _devices is not UNSET:
            devices = []
            for devices_item_data in _devices:
                devices_item = SharedConsignmentLiveDevicesItem.from_dict(
                    devices_item_data
                )

                devices.append(devices_item)

        _open_alerts = d.pop("open_alerts", UNSET)
        open_alerts: list[SharedConsignmentLiveOpenAlertsItem] | Unset = UNSET
        if _open_alerts is not UNSET:
            open_alerts = []
            for open_alerts_item_data in _open_alerts:
                open_alerts_item = SharedConsignmentLiveOpenAlertsItem.from_dict(
                    open_alerts_item_data
                )

                open_alerts.append(open_alerts_item)

        shared_consignment_live = cls(
            as_of=as_of,
            devices=devices,
            open_alerts=open_alerts,
        )

        return shared_consignment_live
