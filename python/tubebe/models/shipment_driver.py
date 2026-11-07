# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="ShipmentDriver")


@_attrs_define
class ShipmentDriver:
    """The person of the organisation driving the shipment who is assigned to it (roadmap 11.18). A person whose only
    access to shipments is the driver role sees, and records deliveries for, only the shipments assigned to them.

    """

    member_id: str
    """ Their membership (GET /people/drivers). """
    assigned_at: datetime.datetime
    email: str | Unset = UNSET
    """ Their address. In API responses only; events carry member_id. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        member_id = self.member_id

        assigned_at = self.assigned_at.isoformat()

        email = self.email

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "member_id": member_id,
                "assigned_at": assigned_at,
            }
        )
        if email is not UNSET:
            field_dict["email"] = email

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        member_id = d.pop("member_id")

        assigned_at = datetime.datetime.fromisoformat(d.pop("assigned_at"))

        email = d.pop("email", UNSET)

        shipment_driver = cls(
            member_id=member_id,
            assigned_at=assigned_at,
            email=email,
        )

        shipment_driver.additional_properties = d
        return shipment_driver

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
