# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.order_accept_lines_item_reason import (
    OrderAcceptLinesItemReason,
    check_order_accept_lines_item_reason,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.quantity import Quantity


T = TypeVar("T", bound="OrderAcceptLinesItem")


@_attrs_define
class OrderAcceptLinesItem:
    """Give accepted_quantity, promised_delivery_date, batch (with expiry_date), reason (with accepted_quantity) or several
    of them.

    """

    line_id: str
    accepted_quantity: Quantity | Unset = UNSET
    reason: OrderAcceptLinesItemReason | Unset = UNSET
    """ Why you accept less than was ordered (the buyer sees it as acceptance_reason). Needs an accepted_quantity
    below the ordered quantity: needs_accepted_quantity, line_accepted_in_full. """
    promised_delivery_date: datetime.date | Unset = UNSET
    """ A line-level promise, when it differs from the order's. """
    batch: str | Unset = UNSET
    """ The batch you allocate to the line (replaces the buyer's): GS1 AI (10) for a health product; never a
    recalled batch. """
    expiry_date: datetime.date | Unset = UNSET
    """ Needs batch; set with it. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        line_id = self.line_id

        accepted_quantity: dict[str, Any] | Unset = UNSET
        if not isinstance(self.accepted_quantity, Unset):
            accepted_quantity = self.accepted_quantity.to_dict()

        reason: str | Unset = UNSET
        if not isinstance(self.reason, Unset):
            reason = self.reason

        promised_delivery_date: str | Unset = UNSET
        if not isinstance(self.promised_delivery_date, Unset):
            promised_delivery_date = self.promised_delivery_date.isoformat()

        batch = self.batch

        expiry_date: str | Unset = UNSET
        if not isinstance(self.expiry_date, Unset):
            expiry_date = self.expiry_date.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "line_id": line_id,
            }
        )
        if accepted_quantity is not UNSET:
            field_dict["accepted_quantity"] = accepted_quantity
        if reason is not UNSET:
            field_dict["reason"] = reason
        if promised_delivery_date is not UNSET:
            field_dict["promised_delivery_date"] = promised_delivery_date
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

        _accepted_quantity = d.pop("accepted_quantity", UNSET)
        accepted_quantity: Quantity | Unset
        if isinstance(_accepted_quantity, Unset):
            accepted_quantity = UNSET
        else:
            accepted_quantity = Quantity.from_dict(_accepted_quantity)

        _reason = d.pop("reason", UNSET)
        reason: OrderAcceptLinesItemReason | Unset
        if isinstance(_reason, Unset):
            reason = UNSET
        else:
            reason = check_order_accept_lines_item_reason(_reason)

        _promised_delivery_date = d.pop("promised_delivery_date", UNSET)
        promised_delivery_date: datetime.date | Unset
        if isinstance(_promised_delivery_date, Unset):
            promised_delivery_date = UNSET
        else:
            promised_delivery_date = datetime.date.fromisoformat(
                _promised_delivery_date
            )

        batch = d.pop("batch", UNSET)

        _expiry_date = d.pop("expiry_date", UNSET)
        expiry_date: datetime.date | Unset
        if isinstance(_expiry_date, Unset):
            expiry_date = UNSET
        else:
            expiry_date = datetime.date.fromisoformat(_expiry_date)

        order_accept_lines_item = cls(
            line_id=line_id,
            accepted_quantity=accepted_quantity,
            reason=reason,
            promised_delivery_date=promised_delivery_date,
            batch=batch,
            expiry_date=expiry_date,
        )

        order_accept_lines_item.additional_properties = d
        return order_accept_lines_item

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
