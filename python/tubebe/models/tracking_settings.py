# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import (
    Any,
    Literal,
    TypeVar,
    cast,
)

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="TrackingSettings")


@_attrs_define
class TrackingSettings:
    """The carrier's live tracking switch and its confirmation that its drivers were given the driver notice."""

    object_: Literal["tracking_settings"]
    organization_id: str
    live_tracking: bool
    driver_notice_version: str | Unset = UNSET
    driver_notice_confirmed_at: datetime.datetime | Unset = UNSET
    driver_notice_confirmed_by: str | Unset = UNSET
    """ The administrator's membership. """
    updated_at: datetime.datetime | Unset = UNSET
    ended_sessions: int | Unset = UNSET
    """ Switching off: the open sessions it ended (sharing_off). """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_

        organization_id = self.organization_id

        live_tracking = self.live_tracking

        driver_notice_version = self.driver_notice_version

        driver_notice_confirmed_at: str | Unset = UNSET
        if not isinstance(self.driver_notice_confirmed_at, Unset):
            driver_notice_confirmed_at = self.driver_notice_confirmed_at.isoformat()

        driver_notice_confirmed_by = self.driver_notice_confirmed_by

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        ended_sessions = self.ended_sessions

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "organization_id": organization_id,
                "live_tracking": live_tracking,
            }
        )
        if driver_notice_version is not UNSET:
            field_dict["driver_notice_version"] = driver_notice_version
        if driver_notice_confirmed_at is not UNSET:
            field_dict["driver_notice_confirmed_at"] = driver_notice_confirmed_at
        if driver_notice_confirmed_by is not UNSET:
            field_dict["driver_notice_confirmed_by"] = driver_notice_confirmed_by
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at
        if ended_sessions is not UNSET:
            field_dict["ended_sessions"] = ended_sessions

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        object_ = cast(Literal["tracking_settings"], d.pop("object"))
        if object_ != "tracking_settings":
            raise ValueError(
                f"object must match const 'tracking_settings', got '{object_}'"
            )

        organization_id = d.pop("organization_id")

        live_tracking = d.pop("live_tracking")

        driver_notice_version = d.pop("driver_notice_version", UNSET)

        _driver_notice_confirmed_at = d.pop("driver_notice_confirmed_at", UNSET)
        driver_notice_confirmed_at: datetime.datetime | Unset
        if isinstance(_driver_notice_confirmed_at, Unset):
            driver_notice_confirmed_at = UNSET
        else:
            driver_notice_confirmed_at = datetime.datetime.fromisoformat(
                _driver_notice_confirmed_at
            )

        driver_notice_confirmed_by = d.pop("driver_notice_confirmed_by", UNSET)

        _updated_at = d.pop("updated_at", UNSET)
        updated_at: datetime.datetime | Unset
        if isinstance(_updated_at, Unset):
            updated_at = UNSET
        else:
            updated_at = datetime.datetime.fromisoformat(_updated_at)

        ended_sessions = d.pop("ended_sessions", UNSET)

        tracking_settings = cls(
            object_=object_,
            organization_id=organization_id,
            live_tracking=live_tracking,
            driver_notice_version=driver_notice_version,
            driver_notice_confirmed_at=driver_notice_confirmed_at,
            driver_notice_confirmed_by=driver_notice_confirmed_by,
            updated_at=updated_at,
            ended_sessions=ended_sessions,
        )

        tracking_settings.additional_properties = d
        return tracking_settings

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
