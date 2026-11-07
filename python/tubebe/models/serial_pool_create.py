# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.serial_pool_create_serial_format import (
    SerialPoolCreateSerialFormat,
    check_serial_pool_create_serial_format,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="SerialPoolCreate")


@_attrs_define
class SerialPoolCreate:
    product_id: str
    """ One of your own products, with a GTIN. The first pool registers the GTIN to your organisation for
    serialisation (one organisation per GTIN). """
    quantity: int
    production_order: str
    location_id: str
    """ The packaging site: one of your own locations. """
    line: str
    serial_format: SerialPoolCreateSerialFormat | Unset = "alphanumeric"
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        product_id = self.product_id

        quantity = self.quantity

        production_order = self.production_order

        location_id = self.location_id

        line = self.line

        serial_format: str | Unset = UNSET
        if not isinstance(self.serial_format, Unset):
            serial_format = self.serial_format

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "product_id": product_id,
                "quantity": quantity,
                "production_order": production_order,
                "location_id": location_id,
                "line": line,
            }
        )
        if serial_format is not UNSET:
            field_dict["serial_format"] = serial_format

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        product_id = d.pop("product_id")

        quantity = d.pop("quantity")

        production_order = d.pop("production_order")

        location_id = d.pop("location_id")

        line = d.pop("line")

        _serial_format = d.pop("serial_format", UNSET)
        serial_format: SerialPoolCreateSerialFormat | Unset
        if isinstance(_serial_format, Unset):
            serial_format = UNSET
        else:
            serial_format = check_serial_pool_create_serial_format(_serial_format)

        serial_pool_create = cls(
            product_id=product_id,
            quantity=quantity,
            production_order=production_order,
            location_id=location_id,
            line=line,
            serial_format=serial_format,
        )

        serial_pool_create.additional_properties = d
        return serial_pool_create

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
