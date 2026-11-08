# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.location_stock_sync_last_error_type_0_code import (
    LocationStockSyncLastErrorType0Code,
    check_location_stock_sync_last_error_type_0_code,
)

T = TypeVar("T", bound="LocationStockSyncLastErrorType0")


@_attrs_define
class LocationStockSyncLastErrorType0:
    code: LocationStockSyncLastErrorType0Code
    at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        code: str = self.code

        at = self.at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "code": code,
                "at": at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        code = check_location_stock_sync_last_error_type_0_code(d.pop("code"))

        at = datetime.datetime.fromisoformat(d.pop("at"))

        location_stock_sync_last_error_type_0 = cls(
            code=code,
            at=at,
        )

        location_stock_sync_last_error_type_0.additional_properties = d
        return location_stock_sync_last_error_type_0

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
