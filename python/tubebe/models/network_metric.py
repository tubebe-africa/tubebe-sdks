# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.network_metric_band import NetworkMetricBand, check_network_metric_band
from ..models.network_metric_direction import (
    NetworkMetricDirection,
    check_network_metric_direction,
)
from ..models.network_metric_name import NetworkMetricName, check_network_metric_name
from ..models.network_metric_period import (
    NetworkMetricPeriod,
    check_network_metric_period,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="NetworkMetric")


@_attrs_define
class NetworkMetric:
    """One self-declared measure: an estimate, never verified, never a gross trade value. The server records the
    catalogue's unit, period (month, or point_in_time for a count today) and direction (inbound, outbound, internal,
    both, none) and declared true; when they are sent they must be the catalogue's (422 must_be_...).

    """

    name: NetworkMetricName
    """ A measure of the catalogue; each is asked of some roles only (422 not_applicable otherwise). Manufacturer,
    producer, distributor, wholesaler: purchase_orders_received, orders_dispatched, deliveries_made, active_skus,
    active_outlets_served, sites. Retailer: purchase_orders_placed, sales_orders, deliveries_received, active_skus,
    outlets. Transport/3PL: deliveries_made, fleet_size, drivers, active_lanes. Freight forwarder: shipments,
    customs_declarations, active_lanes. Warehouse: receipts, dispatches, picks, pallet_capacity, sites. Exporter and
    importer: shipments, customs_declarations, trade_countries (and for exporters suppliers_sourced_from,
    lots_consolidated). Consolidator: shipments, suppliers_sourced_from, lots_consolidated, orders_dispatched. Bank,
    lender, insurer: applications_or_policies, regions_served. Regulator, government, trade body, auditor:
    inspections_or_declarations, agencies_or_sites. Other: purchase_orders_placed, orders_dispatched,
    deliveries_made, sites. """
    band: NetworkMetricBand
    """ A self-declared count in a band: 0_10, 11_50, 51_200, 201_1000, 1001_10000, over_10000, not_tracked,
    prefer_not_to_say. """
    count: int | Unset = UNSET
    """ Optional exact whole number, inside the band (not with not_tracked or prefer_not_to_say). """
    unit: str | Unset = UNSET
    period: NetworkMetricPeriod | Unset = UNSET
    direction: NetworkMetricDirection | Unset = UNSET
    declared: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        name: str = self.name

        band: str = self.band

        count = self.count

        unit = self.unit

        period: str | Unset = UNSET
        if not isinstance(self.period, Unset):
            period = self.period

        direction: str | Unset = UNSET
        if not isinstance(self.direction, Unset):
            direction = self.direction

        declared = self.declared

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
                "band": band,
            }
        )
        if count is not UNSET:
            field_dict["count"] = count
        if unit is not UNSET:
            field_dict["unit"] = unit
        if period is not UNSET:
            field_dict["period"] = period
        if direction is not UNSET:
            field_dict["direction"] = direction
        if declared is not UNSET:
            field_dict["declared"] = declared

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        name = check_network_metric_name(d.pop("name"))

        band = check_network_metric_band(d.pop("band"))

        count = d.pop("count", UNSET)

        unit = d.pop("unit", UNSET)

        _period = d.pop("period", UNSET)
        period: NetworkMetricPeriod | Unset
        if isinstance(_period, Unset):
            period = UNSET
        else:
            period = check_network_metric_period(_period)

        _direction = d.pop("direction", UNSET)
        direction: NetworkMetricDirection | Unset
        if isinstance(_direction, Unset):
            direction = UNSET
        else:
            direction = check_network_metric_direction(_direction)

        declared = d.pop("declared", UNSET)

        network_metric = cls(
            name=name,
            band=band,
            count=count,
            unit=unit,
            period=period,
            direction=direction,
            declared=declared,
        )

        return network_metric
