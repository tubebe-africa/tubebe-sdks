# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.quantity import Quantity


T = TypeVar("T", bound="OrderCreateLinesItem")


@_attrs_define
class OrderCreateLinesItem:
    line_id: str
    product_id: str
    quantity: Quantity
    offer_id: str | Unset = UNSET
    batch: str | Unset = UNSET
    """ A specific batch, when you order one: GS1 AI (10) for a health product; never a recalled batch
    (batch_recalled). """
    expiry_date: datetime.date | Unset = UNSET
    """ Needs batch. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        line_id = self.line_id

        product_id = self.product_id

        quantity = self.quantity.to_dict()

        offer_id = self.offer_id

        batch = self.batch

        expiry_date: str | Unset = UNSET
        if not isinstance(self.expiry_date, Unset):
            expiry_date = self.expiry_date.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "line_id": line_id,
                "product_id": product_id,
                "quantity": quantity,
            }
        )
        if offer_id is not UNSET:
            field_dict["offer_id"] = offer_id
        if batch is not UNSET:
            field_dict["batch"] = batch
        if expiry_date is not UNSET:
            field_dict["expiry_date"] = expiry_date

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.quantity import Quantity

        d = dict(src_dict)
        line_id = d.pop("line_id")

        product_id = d.pop("product_id")

        quantity = Quantity.from_dict(d.pop("quantity"))

        offer_id = d.pop("offer_id", UNSET)

        batch = d.pop("batch", UNSET)

        _expiry_date = d.pop("expiry_date", UNSET)
        expiry_date: datetime.date | Unset
        if isinstance(_expiry_date, Unset):
            expiry_date = UNSET
        else:
            expiry_date = datetime.date.fromisoformat(_expiry_date)

        order_create_lines_item = cls(
            line_id=line_id,
            product_id=product_id,
            quantity=quantity,
            offer_id=offer_id,
            batch=batch,
            expiry_date=expiry_date,
        )

        order_create_lines_item.additional_properties = d
        return order_create_lines_item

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
