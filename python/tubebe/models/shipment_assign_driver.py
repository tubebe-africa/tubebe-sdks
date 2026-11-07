# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from typing_extensions import Self

T = TypeVar("T", bound="ShipmentAssignDriver")


@_attrs_define
class ShipmentAssignDriver:
    member_id: None | str
    """ An active member of your organisation holding the driver role (GET /people/drivers): assigns them, replacing
    any driver assigned before. null removes the driver. """

    def to_dict(self) -> dict[str, Any]:
        member_id: None | str
        member_id = self.member_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "member_id": member_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)

        def _parse_member_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        member_id = _parse_member_id(d.pop("member_id"))

        shipment_assign_driver = cls(
            member_id=member_id,
        )

        return shipment_assign_driver
