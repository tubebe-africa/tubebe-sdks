# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="CommissioningCreate")


@_attrs_define
class CommissioningCreate:
    serial_pool_id: str
    serials: list[str]
    batch: str
    """ A GS1 AI (10) or (21) value: 1 to 20 characters of GS1 AI encodable character set 82. """
    expiry: datetime.date
    """ Printed as AI (17) YYMMDD; not in the past. """
    operation_id: str
    """ Client-generated; a resend with the same content returns the original (200). """
    device_id: str | Unset = UNSET
    """ The line device (printer, camera or line PC). """
    occurred_at: datetime.datetime | Unset = UNSET
    """ When it happened at the line; defaults to now. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        serial_pool_id = self.serial_pool_id

        serials = self.serials

        batch = self.batch

        expiry = self.expiry.isoformat()

        operation_id = self.operation_id

        device_id = self.device_id

        occurred_at: str | Unset = UNSET
        if not isinstance(self.occurred_at, Unset):
            occurred_at = self.occurred_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "serial_pool_id": serial_pool_id,
                "serials": serials,
                "batch": batch,
                "expiry": expiry,
                "operation_id": operation_id,
            }
        )
        if device_id is not UNSET:
            field_dict["device_id"] = device_id
        if occurred_at is not UNSET:
            field_dict["occurred_at"] = occurred_at

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        serial_pool_id = d.pop("serial_pool_id")

        serials = cast(list[str], d.pop("serials"))

        batch = d.pop("batch")

        expiry = datetime.date.fromisoformat(d.pop("expiry"))

        operation_id = d.pop("operation_id")

        device_id = d.pop("device_id", UNSET)

        _occurred_at = d.pop("occurred_at", UNSET)
        occurred_at: datetime.datetime | Unset
        if isinstance(_occurred_at, Unset):
            occurred_at = UNSET
        else:
            occurred_at = datetime.datetime.fromisoformat(_occurred_at)

        commissioning_create = cls(
            serial_pool_id=serial_pool_id,
            serials=serials,
            batch=batch,
            expiry=expiry,
            operation_id=operation_id,
            device_id=device_id,
            occurred_at=occurred_at,
        )

        commissioning_create.additional_properties = d
        return commissioning_create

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
