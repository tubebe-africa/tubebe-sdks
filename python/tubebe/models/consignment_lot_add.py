# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.quantity import Quantity


T = TypeVar("T", bound="ConsignmentLotAdd")


@_attrs_define
class ConsignmentLotAdd:
    lot_id: str
    quantity: Quantity
    packages: int | Unset = UNSET
    sscc: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        lot_id = self.lot_id

        quantity = self.quantity.to_dict()

        packages = self.packages

        sscc = self.sscc

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "lot_id": lot_id,
                "quantity": quantity,
            }
        )
        if packages is not UNSET:
            field_dict["packages"] = packages
        if sscc is not UNSET:
            field_dict["sscc"] = sscc

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.quantity import Quantity

        d = dict(src_dict)
        lot_id = d.pop("lot_id")

        quantity = Quantity.from_dict(d.pop("quantity"))

        packages = d.pop("packages", UNSET)

        sscc = d.pop("sscc", UNSET)

        consignment_lot_add = cls(
            lot_id=lot_id,
            quantity=quantity,
            packages=packages,
            sscc=sscc,
        )

        return consignment_lot_add
