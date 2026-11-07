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

from ..types import UNSET, Unset

T = TypeVar("T", bound="DeliveryCode")


@_attrs_define
class DeliveryCode:
    """The code the consignee's receiver gives the driver at handover; readable only by the consignee, until delivery."""

    object_: Literal["delivery_code"]
    shipment_id: str
    code: str
    usage: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_

        shipment_id = self.shipment_id

        code = self.code

        usage = self.usage

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "shipment_id": shipment_id,
                "code": code,
            }
        )
        if usage is not UNSET:
            field_dict["usage"] = usage

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        object_ = cast(Literal["delivery_code"], d.pop("object"))
        if object_ != "delivery_code":
            raise ValueError(
                f"object must match const 'delivery_code', got '{object_}'"
            )

        shipment_id = d.pop("shipment_id")

        code = d.pop("code")

        usage = d.pop("usage", UNSET)

        delivery_code = cls(
            object_=object_,
            shipment_id=shipment_id,
            code=code,
            usage=usage,
        )

        delivery_code.additional_properties = d
        return delivery_code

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
