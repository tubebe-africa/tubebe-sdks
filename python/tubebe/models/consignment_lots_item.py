# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.quantity import Quantity


T = TypeVar("T", bound="ConsignmentLotsItem")


@_attrs_define
class ConsignmentLotsItem:
    lot_id: str | Unset = UNSET
    gtin: str | Unset = UNSET
    lot_code: str | Unset = UNSET
    product_name: None | str | Unset = UNSET
    quantity: Quantity | Unset = UNSET
    packages: int | None | Unset = UNSET
    sscc: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        lot_id = self.lot_id

        gtin = self.gtin

        lot_code = self.lot_code

        product_name: None | str | Unset
        if isinstance(self.product_name, Unset):
            product_name = UNSET
        else:
            product_name = self.product_name

        quantity: dict[str, Any] | Unset = UNSET
        if not isinstance(self.quantity, Unset):
            quantity = self.quantity.to_dict()

        packages: int | None | Unset
        if isinstance(self.packages, Unset):
            packages = UNSET
        else:
            packages = self.packages

        sscc: None | str | Unset
        if isinstance(self.sscc, Unset):
            sscc = UNSET
        else:
            sscc = self.sscc

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if lot_id is not UNSET:
            field_dict["lot_id"] = lot_id
        if gtin is not UNSET:
            field_dict["gtin"] = gtin
        if lot_code is not UNSET:
            field_dict["lot_code"] = lot_code
        if product_name is not UNSET:
            field_dict["product_name"] = product_name
        if quantity is not UNSET:
            field_dict["quantity"] = quantity
        if packages is not UNSET:
            field_dict["packages"] = packages
        if sscc is not UNSET:
            field_dict["sscc"] = sscc

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.quantity import Quantity

        d = dict(src_dict)
        lot_id = d.pop("lot_id", UNSET)

        gtin = d.pop("gtin", UNSET)

        lot_code = d.pop("lot_code", UNSET)

        def _parse_product_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        product_name = _parse_product_name(d.pop("product_name", UNSET))

        _quantity = d.pop("quantity", UNSET)
        quantity: Quantity | Unset
        if isinstance(_quantity, Unset):
            quantity = UNSET
        else:
            quantity = Quantity.from_dict(_quantity)

        def _parse_packages(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        packages = _parse_packages(d.pop("packages", UNSET))

        def _parse_sscc(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sscc = _parse_sscc(d.pop("sscc", UNSET))

        consignment_lots_item = cls(
            lot_id=lot_id,
            gtin=gtin,
            lot_code=lot_code,
            product_name=product_name,
            quantity=quantity,
            packages=packages,
            sscc=sscc,
        )

        consignment_lots_item.additional_properties = d
        return consignment_lots_item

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
