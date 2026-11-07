# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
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

from ..models.cold_chain_analytics_group_by import (
    ColdChainAnalyticsGroupBy,
    check_cold_chain_analytics_group_by,
)

if TYPE_CHECKING:
    from ..models.cold_chain_analytics_data_item import ColdChainAnalyticsDataItem


T = TypeVar("T", bound="ColdChainAnalytics")


@_attrs_define
class ColdChainAnalytics:
    """Your own records only: time in range (share of readings), min, max, mean, MKT, excursions and minutes, silent
    alerts, by consignment, lane, carrier (the carrier scorecard: yours alone), pack house, custodian or day.

    """

    object_: Literal["cold_chain_analytics"]
    group_by: ColdChainAnalyticsGroupBy
    from_: datetime.datetime
    to: datetime.datetime
    time_in_range_basis: Literal["share_of_readings"]
    data: list[ColdChainAnalyticsDataItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_

        group_by: str = self.group_by

        from_ = self.from_.isoformat()

        to = self.to.isoformat()

        time_in_range_basis = self.time_in_range_basis

        data = []
        for data_item_data in self.data:
            data_item = data_item_data.to_dict()
            data.append(data_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "group_by": group_by,
                "from": from_,
                "to": to,
                "time_in_range_basis": time_in_range_basis,
                "data": data,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.cold_chain_analytics_data_item import (
            ColdChainAnalyticsDataItem,
        )

        d = dict(src_dict)
        object_ = cast(Literal["cold_chain_analytics"], d.pop("object"))
        if object_ != "cold_chain_analytics":
            raise ValueError(
                f"object must match const 'cold_chain_analytics', got '{object_}'"
            )

        group_by = check_cold_chain_analytics_group_by(d.pop("group_by"))

        from_ = datetime.datetime.fromisoformat(d.pop("from"))

        to = datetime.datetime.fromisoformat(d.pop("to"))

        time_in_range_basis = cast(
            Literal["share_of_readings"], d.pop("time_in_range_basis")
        )
        if time_in_range_basis != "share_of_readings":
            raise ValueError(
                f"time_in_range_basis must match const 'share_of_readings', got '{time_in_range_basis}'"
            )

        data = []
        _data = d.pop("data")
        for data_item_data in _data:
            data_item = ColdChainAnalyticsDataItem.from_dict(data_item_data)

            data.append(data_item)

        cold_chain_analytics = cls(
            object_=object_,
            group_by=group_by,
            from_=from_,
            to=to,
            time_in_range_basis=time_in_range_basis,
            data=data,
        )

        cold_chain_analytics.additional_properties = d
        return cold_chain_analytics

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
