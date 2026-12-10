# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.recall_report_serials_item_state import (
    RecallReportSerialsItemState,
    check_recall_report_serials_item_state,
)

T = TypeVar("T", bound="RecallReportSerialsItem")


@_attrs_define
class RecallReportSerialsItem:
    state: RecallReportSerialsItemState
    decommission_reason: None | str
    count: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        state: str = self.state

        decommission_reason: None | str
        decommission_reason = self.decommission_reason

        count = self.count

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "state": state,
                "decommission_reason": decommission_reason,
                "count": count,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        state = check_recall_report_serials_item_state(d.pop("state"))

        def _parse_decommission_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        decommission_reason = _parse_decommission_reason(d.pop("decommission_reason"))

        count = d.pop("count")

        recall_report_serials_item = cls(
            state=state,
            decommission_reason=decommission_reason,
            count=count,
        )

        recall_report_serials_item.additional_properties = d
        return recall_report_serials_item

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
