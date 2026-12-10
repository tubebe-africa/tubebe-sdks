# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

T = TypeVar("T", bound="RecallReportProgress")


@_attrs_define
class RecallReportProgress:
    """Across everyone who handled the batch."""

    organisations: int
    acknowledged: int
    on_hand: str
    """ Held across the chain now, as a decimal string. """
    quarantined: str
    """ Of that, quarantined. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        organisations = self.organisations

        acknowledged = self.acknowledged

        on_hand = self.on_hand

        quarantined = self.quarantined

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "organisations": organisations,
                "acknowledged": acknowledged,
                "on_hand": on_hand,
                "quarantined": quarantined,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        organisations = d.pop("organisations")

        acknowledged = d.pop("acknowledged")

        on_hand = d.pop("on_hand")

        quarantined = d.pop("quarantined")

        recall_report_progress = cls(
            organisations=organisations,
            acknowledged=acknowledged,
            on_hand=on_hand,
            quarantined=quarantined,
        )

        recall_report_progress.additional_properties = d
        return recall_report_progress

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
