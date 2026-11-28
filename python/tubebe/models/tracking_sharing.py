# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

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

from ..models.tracking_sharing_organization_sharing import (
    TrackingSharingOrganizationSharing,
    check_tracking_sharing_organization_sharing,
)
from ..models.tracking_sharing_sharing import (
    TrackingSharingSharing,
    check_tracking_sharing_sharing,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="TrackingSharing")


@_attrs_define
class TrackingSharing:
    object_: Literal["tracking_sharing"]
    shipment_id: str
    sharing: TrackingSharingSharing
    organization_sharing: TrackingSharingOrganizationSharing
    ended_session_id: str | Unset = UNSET
    """ The session switching off ended. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_

        shipment_id = self.shipment_id

        sharing: str = self.sharing

        organization_sharing: str = self.organization_sharing

        ended_session_id = self.ended_session_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "shipment_id": shipment_id,
                "sharing": sharing,
                "organization_sharing": organization_sharing,
            }
        )
        if ended_session_id is not UNSET:
            field_dict["ended_session_id"] = ended_session_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        object_ = cast(Literal["tracking_sharing"], d.pop("object"))
        if object_ != "tracking_sharing":
            raise ValueError(
                f"object must match const 'tracking_sharing', got '{object_}'"
            )

        shipment_id = d.pop("shipment_id")

        sharing = check_tracking_sharing_sharing(d.pop("sharing"))

        organization_sharing = check_tracking_sharing_organization_sharing(
            d.pop("organization_sharing")
        )

        ended_session_id = d.pop("ended_session_id", UNSET)

        tracking_sharing = cls(
            object_=object_,
            shipment_id=shipment_id,
            sharing=sharing,
            organization_sharing=organization_sharing,
            ended_session_id=ended_session_id,
        )

        tracking_sharing.additional_properties = d
        return tracking_sharing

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
