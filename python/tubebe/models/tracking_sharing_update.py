# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.tracking_sharing_update_sharing import (
    TrackingSharingUpdateSharing,
    check_tracking_sharing_update_sharing,
)

T = TypeVar("T", bound="TrackingSharingUpdate")


@_attrs_define
class TrackingSharingUpdate:
    sharing: TrackingSharingUpdateSharing
    """ off ends the open session (sharing_off) and hides positions at once; on lifts the shipment's switch (the
    organisation's setting applies). """

    def to_dict(self) -> dict[str, Any]:
        sharing: str = self.sharing

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "sharing": sharing,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        sharing = check_tracking_sharing_update_sharing(d.pop("sharing"))

        tracking_sharing_update = cls(
            sharing=sharing,
        )

        return tracking_sharing_update
