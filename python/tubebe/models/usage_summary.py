# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import (
    TYPE_CHECKING,
    Any,
    Literal,
    TypeVar,
    cast,
)

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.usage_summary_environment import (
    UsageSummaryEnvironment,
    check_usage_summary_environment,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.billing_exemption import BillingExemption
    from ..models.usage_summary_active_outlets_item import UsageSummaryActiveOutletsItem
    from ..models.usage_summary_meters_item import UsageSummaryMetersItem


T = TypeVar("T", bound="UsageSummary")


@_attrs_define
class UsageSummary:
    object_: Literal["usage_summary"]
    month: str
    environment: UsageSummaryEnvironment
    billable: bool
    """ Only production usage is billable: false in the sandbox, and false when a billing exemption covers the whole
    month. Records inside an exemption are marked billing_exempt (GET /usage/records). """
    meters: list[UsageSummaryMetersItem]
    active_outlets: list[UsageSummaryActiveOutletsItem]
    """ The outlets that count as active this month (DS-149), with how many qualifying movements each recorded. """
    billing_exemption: BillingExemption | Unset = UNSET
    """ Present when the organisation is billing-exempt now: its usage is measured and reconciled like everyone's,
    but never billed (usage records inside the exemption carry billing_exempt). Set and lifted only by Tubebe, as an
    owner decision, audited; an organisation cannot change it. Absent when the organisation is billed normally. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_

        month = self.month

        environment: str = self.environment

        billable = self.billable

        meters = []
        for meters_item_data in self.meters:
            meters_item = meters_item_data.to_dict()
            meters.append(meters_item)

        active_outlets = []
        for active_outlets_item_data in self.active_outlets:
            active_outlets_item = active_outlets_item_data.to_dict()
            active_outlets.append(active_outlets_item)

        billing_exemption: dict[str, Any] | Unset = UNSET
        if not isinstance(self.billing_exemption, Unset):
            billing_exemption = self.billing_exemption.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "month": month,
                "environment": environment,
                "billable": billable,
                "meters": meters,
                "active_outlets": active_outlets,
            }
        )
        if billing_exemption is not UNSET:
            field_dict["billing_exemption"] = billing_exemption

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.billing_exemption import BillingExemption
        from ..models.usage_summary_active_outlets_item import (
            UsageSummaryActiveOutletsItem,
        )
        from ..models.usage_summary_meters_item import (
            UsageSummaryMetersItem,
        )

        d = dict(src_dict)
        object_ = cast(Literal["usage_summary"], d.pop("object"))
        if object_ != "usage_summary":
            raise ValueError(
                f"object must match const 'usage_summary', got '{object_}'"
            )

        month = d.pop("month")

        environment = check_usage_summary_environment(d.pop("environment"))

        billable = d.pop("billable")

        meters = []
        _meters = d.pop("meters")
        for meters_item_data in _meters:
            meters_item = UsageSummaryMetersItem.from_dict(meters_item_data)

            meters.append(meters_item)

        active_outlets = []
        _active_outlets = d.pop("active_outlets")
        for active_outlets_item_data in _active_outlets:
            active_outlets_item = UsageSummaryActiveOutletsItem.from_dict(
                active_outlets_item_data
            )

            active_outlets.append(active_outlets_item)

        _billing_exemption = d.pop("billing_exemption", UNSET)
        billing_exemption: BillingExemption | Unset
        if isinstance(_billing_exemption, Unset):
            billing_exemption = UNSET
        else:
            billing_exemption = BillingExemption.from_dict(_billing_exemption)

        usage_summary = cls(
            object_=object_,
            month=month,
            environment=environment,
            billable=billable,
            meters=meters,
            active_outlets=active_outlets,
            billing_exemption=billing_exemption,
        )

        usage_summary.additional_properties = d
        return usage_summary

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
