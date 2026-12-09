# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="AggregationCreateChildrenItem")


@_attrs_define
class AggregationCreateChildrenItem:
    gtin: str | Unset = UNSET
    serial: str | Unset = UNSET
    sscc: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        gtin = self.gtin

        serial = self.serial

        sscc = self.sscc

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if gtin is not UNSET:
            field_dict["gtin"] = gtin
        if serial is not UNSET:
            field_dict["serial"] = serial
        if sscc is not UNSET:
            field_dict["sscc"] = sscc

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        gtin = d.pop("gtin", UNSET)

        serial = d.pop("serial", UNSET)

        sscc = d.pop("sscc", UNSET)

        aggregation_create_children_item = cls(
            gtin=gtin,
            serial=serial,
            sscc=sscc,
        )

        return aggregation_create_children_item
