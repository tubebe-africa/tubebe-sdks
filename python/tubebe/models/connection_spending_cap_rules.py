# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

T = TypeVar("T", bound="ConnectionSpendingCapRules")


@_attrs_define
class ConnectionSpendingCapRules:
    warning_percent: int
    reached_percent: int
    alert: str
    pause: str
    never_blocked: str
    basis: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        warning_percent = self.warning_percent

        reached_percent = self.reached_percent

        alert = self.alert

        pause = self.pause

        never_blocked = self.never_blocked

        basis = self.basis

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "warning_percent": warning_percent,
                "reached_percent": reached_percent,
                "alert": alert,
                "pause": pause,
                "never_blocked": never_blocked,
                "basis": basis,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        warning_percent = d.pop("warning_percent")

        reached_percent = d.pop("reached_percent")

        alert = d.pop("alert")

        pause = d.pop("pause")

        never_blocked = d.pop("never_blocked")

        basis = d.pop("basis")

        connection_spending_cap_rules = cls(
            warning_percent=warning_percent,
            reached_percent=reached_percent,
            alert=alert,
            pause=pause,
            never_blocked=never_blocked,
            basis=basis,
        )

        connection_spending_cap_rules.additional_properties = d
        return connection_spending_cap_rules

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
