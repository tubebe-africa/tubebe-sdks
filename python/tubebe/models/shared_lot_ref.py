# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.shared_quantity import SharedQuantity


T = TypeVar("T", bound="SharedLotRef")


@_attrs_define
class SharedLotRef:
    lot_id: str | Unset = UNSET
    gtin: str | Unset = UNSET
    lot_code: str | Unset = UNSET
    quantity: None | SharedQuantity | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.shared_quantity import SharedQuantity

        lot_id = self.lot_id

        gtin = self.gtin

        lot_code = self.lot_code

        quantity: dict[str, Any] | None | Unset
        if isinstance(self.quantity, Unset):
            quantity = UNSET
        elif isinstance(self.quantity, SharedQuantity):
            quantity = self.quantity.to_dict()
        else:
            quantity = self.quantity

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if lot_id is not UNSET:
            field_dict["lot_id"] = lot_id
        if gtin is not UNSET:
            field_dict["gtin"] = gtin
        if lot_code is not UNSET:
            field_dict["lot_code"] = lot_code
        if quantity is not UNSET:
            field_dict["quantity"] = quantity

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.shared_quantity import SharedQuantity

        d = dict(src_dict)
        lot_id = d.pop("lot_id", UNSET)

        gtin = d.pop("gtin", UNSET)

        lot_code = d.pop("lot_code", UNSET)

        def _parse_quantity(data: object) -> None | SharedQuantity | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                quantity_type_0 = SharedQuantity.from_dict(data)

                return quantity_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SharedQuantity | Unset, data)

        quantity = _parse_quantity(d.pop("quantity", UNSET))

        shared_lot_ref = cls(
            lot_id=lot_id,
            gtin=gtin,
            lot_code=lot_code,
            quantity=quantity,
        )

        return shared_lot_ref
