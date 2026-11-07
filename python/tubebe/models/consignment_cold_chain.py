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

if TYPE_CHECKING:
    from ..models.cold_chain_alert import ColdChainAlert
    from ..models.consignment_cold_chain_hours_item import ConsignmentColdChainHoursItem
    from ..models.consignment_cold_chain_summary import ConsignmentColdChainSummary


T = TypeVar("T", bound="ConsignmentColdChain")


@_attrs_define
class ConsignmentColdChain:
    object_: Literal["consignment_cold_chain"]
    consignment_id: str
    summary: ConsignmentColdChainSummary
    """ Readings, time in range (share of readings), min, max, mean, MKT where the profile says it applies,
    excursions and their minutes, status (in_range, excursion, breach, no_data). """
    hours: list[ConsignmentColdChainHoursItem]
    alerts: list[ColdChainAlert]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_

        consignment_id = self.consignment_id

        summary = self.summary.to_dict()

        hours = []
        for hours_item_data in self.hours:
            hours_item = hours_item_data.to_dict()
            hours.append(hours_item)

        alerts = []
        for alerts_item_data in self.alerts:
            alerts_item = alerts_item_data.to_dict()
            alerts.append(alerts_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "consignment_id": consignment_id,
                "summary": summary,
                "hours": hours,
                "alerts": alerts,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.cold_chain_alert import ColdChainAlert
        from ..models.consignment_cold_chain_hours_item import (
            ConsignmentColdChainHoursItem,
        )
        from ..models.consignment_cold_chain_summary import (
            ConsignmentColdChainSummary,
        )

        d = dict(src_dict)
        object_ = cast(Literal["consignment_cold_chain"], d.pop("object"))
        if object_ != "consignment_cold_chain":
            raise ValueError(
                f"object must match const 'consignment_cold_chain', got '{object_}'"
            )

        consignment_id = d.pop("consignment_id")

        summary = ConsignmentColdChainSummary.from_dict(d.pop("summary"))

        hours = []
        _hours = d.pop("hours")
        for hours_item_data in _hours:
            hours_item = ConsignmentColdChainHoursItem.from_dict(hours_item_data)

            hours.append(hours_item)

        alerts = []
        _alerts = d.pop("alerts")
        for alerts_item_data in _alerts:
            alerts_item = ColdChainAlert.from_dict(alerts_item_data)

            alerts.append(alerts_item)

        consignment_cold_chain = cls(
            object_=object_,
            consignment_id=consignment_id,
            summary=summary,
            hours=hours,
            alerts=alerts,
        )

        consignment_cold_chain.additional_properties = d
        return consignment_cold_chain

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
