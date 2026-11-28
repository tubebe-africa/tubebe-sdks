# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="TrackingSettingsUpdate")


@_attrs_define
class TrackingSettingsUpdate:
    live_tracking: bool | Unset = UNSET
    """ true needs driver_notice_version in the same request (422 tracking_notice_required). """
    driver_notice_version: str | Unset = UNSET
    """ The version of the Tubebe driver notice you confirm you gave your drivers; recorded with who confirmed and
    when. """

    def to_dict(self) -> dict[str, Any]:
        live_tracking = self.live_tracking

        driver_notice_version = self.driver_notice_version

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if live_tracking is not UNSET:
            field_dict["live_tracking"] = live_tracking
        if driver_notice_version is not UNSET:
            field_dict["driver_notice_version"] = driver_notice_version

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        live_tracking = d.pop("live_tracking", UNSET)

        driver_notice_version = d.pop("driver_notice_version", UNSET)

        tracking_settings_update = cls(
            live_tracking=live_tracking,
            driver_notice_version=driver_notice_version,
        )

        return tracking_settings_update
