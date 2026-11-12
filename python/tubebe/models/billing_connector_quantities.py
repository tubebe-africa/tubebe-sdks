# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

T = TypeVar("T", bound="BillingConnectorQuantities")


@_attrs_define
class BillingConnectorQuantities:
    """On a connector add-on line (TB-CONN-CNX-001) billed by active connections: the order form's quantity, the most
    connections active on any one EAT day of the month (a paused or disabled connection is not active), the plan's
    inclusion and the billed quantity, min(contracted, active_peak) less the inclusion, never below 0. Absent on every
    other line, and while billing by active connections is not switched on for you.

    """

    contracted: int
    active_peak: int
    included: str
    billed: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        contracted = self.contracted

        active_peak = self.active_peak

        included = self.included

        billed = self.billed

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "contracted": contracted,
                "active_peak": active_peak,
                "included": included,
                "billed": billed,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        contracted = d.pop("contracted")

        active_peak = d.pop("active_peak")

        included = d.pop("included")

        billed = d.pop("billed")

        billing_connector_quantities = cls(
            contracted=contracted,
            active_peak=active_peak,
            included=included,
            billed=billed,
        )

        billing_connector_quantities.additional_properties = d
        return billing_connector_quantities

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
