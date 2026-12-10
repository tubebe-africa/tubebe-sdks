# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

if TYPE_CHECKING:
    from ..models.recall_report_others_by_role import RecallReportOthersByRole


T = TypeVar("T", bound="RecallReportOthers")


@_attrs_define
class RecallReportOthers:
    """Everyone else who handled the batch, as totals only."""

    organisations: int
    by_role: RecallReportOthersByRole
    """ How many held, bought, sold, shipped, received, carried, checked or dispensed it (an organisation counts
    once per role). """
    acknowledged: int
    return_requested: int
    late: int
    """ Handled the batch after the recall was issued. """
    on_hand: str
    quarantined: str
    shipments: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        organisations = self.organisations

        by_role = self.by_role.to_dict()

        acknowledged = self.acknowledged

        return_requested = self.return_requested

        late = self.late

        on_hand = self.on_hand

        quarantined = self.quarantined

        shipments = self.shipments

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "organisations": organisations,
                "by_role": by_role,
                "acknowledged": acknowledged,
                "return_requested": return_requested,
                "late": late,
                "on_hand": on_hand,
                "quarantined": quarantined,
                "shipments": shipments,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.recall_report_others_by_role import (
            RecallReportOthersByRole,
        )

        d = dict(src_dict)
        organisations = d.pop("organisations")

        by_role = RecallReportOthersByRole.from_dict(d.pop("by_role"))

        acknowledged = d.pop("acknowledged")

        return_requested = d.pop("return_requested")

        late = d.pop("late")

        on_hand = d.pop("on_hand")

        quarantined = d.pop("quarantined")

        shipments = d.pop("shipments")

        recall_report_others = cls(
            organisations=organisations,
            by_role=by_role,
            acknowledged=acknowledged,
            return_requested=return_requested,
            late=late,
            on_hand=on_hand,
            quarantined=quarantined,
            shipments=shipments,
        )

        recall_report_others.additional_properties = d
        return recall_report_others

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
