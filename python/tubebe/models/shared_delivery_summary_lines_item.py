# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

if TYPE_CHECKING:
    from ..models.quantity import Quantity


T = TypeVar("T", bound="SharedDeliverySummaryLinesItem")


@_attrs_define
class SharedDeliverySummaryLinesItem:
    line_id: str
    received_quantity: Quantity

    def to_dict(self) -> dict[str, Any]:
        line_id = self.line_id

        received_quantity = self.received_quantity.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "line_id": line_id,
                "received_quantity": received_quantity,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.quantity import Quantity

        d = dict(src_dict)
        line_id = d.pop("line_id")

        received_quantity = Quantity.from_dict(d.pop("received_quantity"))

        shared_delivery_summary_lines_item = cls(
            line_id=line_id,
            received_quantity=received_quantity,
        )

        return shared_delivery_summary_lines_item
