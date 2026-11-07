# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="DeviceKeyCreate")


@_attrs_define
class DeviceKeyCreate:
    name: str
    device_id: str | Unset = UNSET
    """ Omit for a gateway key (writes for any of your devices, named per request). """

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        device_id = self.device_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
            }
        )
        if device_id is not UNSET:
            field_dict["device_id"] = device_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        name = d.pop("name")

        device_id = d.pop("device_id", UNSET)

        device_key_create = cls(
            name=name,
            device_id=device_id,
        )

        return device_key_create
