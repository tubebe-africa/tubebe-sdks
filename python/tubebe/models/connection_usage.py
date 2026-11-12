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

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.connection_cost_estimate import ConnectionCostEstimate
    from ..models.connection_spending_cap_summary import ConnectionSpendingCapSummary
    from ..models.connection_usage_allowance import ConnectionUsageAllowance
    from ..models.connection_usage_connections_item import (
        ConnectionUsageConnectionsItem,
    )


T = TypeVar("T", bound="ConnectionUsage")


@_attrs_define
class ConnectionUsage:
    """What your organisation's connected systems used in one month (East Africa Time), and its connection allowance.
    Technical activity (calls, documents) is shown apart from billable usage; nothing here is a price or a charge.

    """

    object_: Literal["connection_usage"]
    month: str
    """ YYYY-MM, East Africa Time. """
    allowance: ConnectionUsageAllowance
    sync_unbilled: bool
    """ Whether a connector's own calls for its connection are not billed as API calls for your organisation today.
    """
    fair_use_per_day: int
    """ The calls per connection per day a connector may make without them counting as API calls, when sync_unbilled
    is true. """
    connections: list[ConnectionUsageConnectionsItem]
    estimate: ConnectionCostEstimate | None | Unset = UNSET
    """ The month's estimated Connect charge; null while estimates are off for your organisation. """
    spending_cap: ConnectionSpendingCapSummary | None | Unset = UNSET
    """ Your spending cap this month; null while caps are off for your organisation, or for another month. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.connection_cost_estimate import (
            ConnectionCostEstimate,
        )
        from ..models.connection_spending_cap_summary import (
            ConnectionSpendingCapSummary,
        )

        object_ = self.object_

        month = self.month

        allowance = self.allowance.to_dict()

        sync_unbilled = self.sync_unbilled

        fair_use_per_day = self.fair_use_per_day

        connections = []
        for connections_item_data in self.connections:
            connections_item = connections_item_data.to_dict()
            connections.append(connections_item)

        estimate: dict[str, Any] | None | Unset
        if isinstance(self.estimate, Unset):
            estimate = UNSET
        elif isinstance(self.estimate, ConnectionCostEstimate):
            estimate = self.estimate.to_dict()
        else:
            estimate = self.estimate

        spending_cap: dict[str, Any] | None | Unset
        if isinstance(self.spending_cap, Unset):
            spending_cap = UNSET
        elif isinstance(self.spending_cap, ConnectionSpendingCapSummary):
            spending_cap = self.spending_cap.to_dict()
        else:
            spending_cap = self.spending_cap

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "month": month,
                "allowance": allowance,
                "sync_unbilled": sync_unbilled,
                "fair_use_per_day": fair_use_per_day,
                "connections": connections,
            }
        )
        if estimate is not UNSET:
            field_dict["estimate"] = estimate
        if spending_cap is not UNSET:
            field_dict["spending_cap"] = spending_cap

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.connection_cost_estimate import (
            ConnectionCostEstimate,
        )
        from ..models.connection_spending_cap_summary import (
            ConnectionSpendingCapSummary,
        )
        from ..models.connection_usage_allowance import (
            ConnectionUsageAllowance,
        )
        from ..models.connection_usage_connections_item import (
            ConnectionUsageConnectionsItem,
        )

        d = dict(src_dict)
        object_ = cast(Literal["connection_usage"], d.pop("object"))
        if object_ != "connection_usage":
            raise ValueError(
                f"object must match const 'connection_usage', got '{object_}'"
            )

        month = d.pop("month")

        allowance = ConnectionUsageAllowance.from_dict(d.pop("allowance"))

        sync_unbilled = d.pop("sync_unbilled")

        fair_use_per_day = d.pop("fair_use_per_day")

        connections = []
        _connections = d.pop("connections")
        for connections_item_data in _connections:
            connections_item = ConnectionUsageConnectionsItem.from_dict(
                connections_item_data
            )

            connections.append(connections_item)

        def _parse_estimate(data: object) -> ConnectionCostEstimate | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                estimate_type_0 = ConnectionCostEstimate.from_dict(data)

                return estimate_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ConnectionCostEstimate | None | Unset, data)

        estimate = _parse_estimate(d.pop("estimate", UNSET))

        def _parse_spending_cap(
            data: object,
        ) -> ConnectionSpendingCapSummary | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                spending_cap_type_0 = ConnectionSpendingCapSummary.from_dict(data)

                return spending_cap_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ConnectionSpendingCapSummary | None | Unset, data)

        spending_cap = _parse_spending_cap(d.pop("spending_cap", UNSET))

        connection_usage = cls(
            object_=object_,
            month=month,
            allowance=allowance,
            sync_unbilled=sync_unbilled,
            fair_use_per_day=fair_use_per_day,
            connections=connections,
            estimate=estimate,
            spending_cap=spending_cap,
        )

        connection_usage.additional_properties = d
        return connection_usage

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
