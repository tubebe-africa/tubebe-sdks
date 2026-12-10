# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

T = TypeVar("T", bound="RecallReportShipmentsItem")


@_attrs_define
class RecallReportShipmentsItem:
    shipment_id: str
    from_: str
    to: str
    shipped_at: datetime.datetime
    status: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        shipment_id = self.shipment_id

        from_ = self.from_

        to = self.to

        shipped_at = self.shipped_at.isoformat()

        status = self.status

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "shipment_id": shipment_id,
                "from": from_,
                "to": to,
                "shipped_at": shipped_at,
                "status": status,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        shipment_id = d.pop("shipment_id")

        from_ = d.pop("from")

        to = d.pop("to")

        shipped_at = datetime.datetime.fromisoformat(d.pop("shipped_at"))

        status = d.pop("status")

        recall_report_shipments_item = cls(
            shipment_id=shipment_id,
            from_=from_,
            to=to,
            shipped_at=shipped_at,
            status=status,
        )

        recall_report_shipments_item.additional_properties = d
        return recall_report_shipments_item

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
