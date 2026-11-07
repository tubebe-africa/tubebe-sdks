# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import (
    TYPE_CHECKING,
    Any,
    Literal,
    TypeVar,
    cast,
)

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.consignment_live_devices_item import ConsignmentLiveDevicesItem
    from ..models.consignment_live_open_alerts_item import ConsignmentLiveOpenAlertsItem


T = TypeVar("T", bound="ConsignmentLive")


@_attrs_define
class ConsignmentLive:
    object_: Literal["consignment_live"]
    consignment_id: str
    status: str
    devices: list[ConsignmentLiveDevicesItem]
    """ Each assigned device: latest reading, battery, position (precise: the exporter's own view) and whether it is
    silent. """
    open_alerts: list[ConsignmentLiveOpenAlertsItem]
    as_of: datetime.datetime
    cold_chain_status: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_

        consignment_id = self.consignment_id

        status = self.status

        devices = []
        for devices_item_data in self.devices:
            devices_item = devices_item_data.to_dict()
            devices.append(devices_item)

        open_alerts = []
        for open_alerts_item_data in self.open_alerts:
            open_alerts_item = open_alerts_item_data.to_dict()
            open_alerts.append(open_alerts_item)

        as_of = self.as_of.isoformat()

        cold_chain_status: None | str | Unset
        if isinstance(self.cold_chain_status, Unset):
            cold_chain_status = UNSET
        else:
            cold_chain_status = self.cold_chain_status

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "consignment_id": consignment_id,
                "status": status,
                "devices": devices,
                "open_alerts": open_alerts,
                "as_of": as_of,
            }
        )
        if cold_chain_status is not UNSET:
            field_dict["cold_chain_status"] = cold_chain_status

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.consignment_live_devices_item import (
            ConsignmentLiveDevicesItem,
        )
        from ..models.consignment_live_open_alerts_item import (
            ConsignmentLiveOpenAlertsItem,
        )

        d = dict(src_dict)
        object_ = cast(Literal["consignment_live"], d.pop("object"))
        if object_ != "consignment_live":
            raise ValueError(
                f"object must match const 'consignment_live', got '{object_}'"
            )

        consignment_id = d.pop("consignment_id")

        status = d.pop("status")

        devices = []
        _devices = d.pop("devices")
        for devices_item_data in _devices:
            devices_item = ConsignmentLiveDevicesItem.from_dict(devices_item_data)

            devices.append(devices_item)

        open_alerts = []
        _open_alerts = d.pop("open_alerts")
        for open_alerts_item_data in _open_alerts:
            open_alerts_item = ConsignmentLiveOpenAlertsItem.from_dict(
                open_alerts_item_data
            )

            open_alerts.append(open_alerts_item)

        as_of = datetime.datetime.fromisoformat(d.pop("as_of"))

        def _parse_cold_chain_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cold_chain_status = _parse_cold_chain_status(d.pop("cold_chain_status", UNSET))

        consignment_live = cls(
            object_=object_,
            consignment_id=consignment_id,
            status=status,
            devices=devices,
            open_alerts=open_alerts,
            as_of=as_of,
            cold_chain_status=cold_chain_status,
        )

        consignment_live.additional_properties = d
        return consignment_live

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
