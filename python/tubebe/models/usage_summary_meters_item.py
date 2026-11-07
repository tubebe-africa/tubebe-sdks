# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.usage_summary_meters_item_status import (
    UsageSummaryMetersItemStatus,
    check_usage_summary_meters_item_status,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="UsageSummaryMetersItem")


@_attrs_define
class UsageSummaryMetersItem:
    meter: str
    product: str
    unit: str
    quantity: str
    status: UsageSummaryMetersItemStatus
    """ Meter Control Contract state; proposed meters are measured but not yet approved for billing. """
    description: str
    included: int | None | Unset = UNSET
    """ What your plan includes of this meter in the month: the included quantity of your active price book for your
    plan (whole units). Usage beyond it is charged at your plan's rates, never refused. Null when your plan sets no
    inclusion for the meter (no commercial contract, no approved price book, or a meter charged from the first unit
    or not at all). Always sent. """
    remaining: int | None | Unset = UNSET
    """ What is left of the inclusion this month (included minus quantity, in whole units); never negative: 0 once
    usage reaches the inclusion, after which usage is charged. Null when included is null. Always sent (optional in
    the schema only so that the change is additive). """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        meter = self.meter

        product = self.product

        unit = self.unit

        quantity = self.quantity

        status: str = self.status

        description = self.description

        included: int | None | Unset
        if isinstance(self.included, Unset):
            included = UNSET
        else:
            included = self.included

        remaining: int | None | Unset
        if isinstance(self.remaining, Unset):
            remaining = UNSET
        else:
            remaining = self.remaining

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "meter": meter,
                "product": product,
                "unit": unit,
                "quantity": quantity,
                "status": status,
                "description": description,
            }
        )
        if included is not UNSET:
            field_dict["included"] = included
        if remaining is not UNSET:
            field_dict["remaining"] = remaining

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        meter = d.pop("meter")

        product = d.pop("product")

        unit = d.pop("unit")

        quantity = d.pop("quantity")

        status = check_usage_summary_meters_item_status(d.pop("status"))

        description = d.pop("description")

        def _parse_included(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        included = _parse_included(d.pop("included", UNSET))

        def _parse_remaining(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        remaining = _parse_remaining(d.pop("remaining", UNSET))

        usage_summary_meters_item = cls(
            meter=meter,
            product=product,
            unit=unit,
            quantity=quantity,
            status=status,
            description=description,
            included=included,
            remaining=remaining,
        )

        usage_summary_meters_item.additional_properties = d
        return usage_summary_meters_item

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
