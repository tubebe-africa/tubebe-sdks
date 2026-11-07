# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

NetworkMetricName = Literal[
    "active_lanes",
    "active_outlets_served",
    "active_skus",
    "agencies_or_sites",
    "applications_or_policies",
    "customs_declarations",
    "deliveries_made",
    "deliveries_received",
    "dispatches",
    "drivers",
    "fleet_size",
    "inspections_or_declarations",
    "lots_consolidated",
    "orders_dispatched",
    "outlets",
    "pallet_capacity",
    "picks",
    "purchase_orders_placed",
    "purchase_orders_received",
    "receipts",
    "regions_served",
    "sales_orders",
    "shipments",
    "sites",
    "suppliers_sourced_from",
    "trade_countries",
]

NETWORK_METRIC_NAME_VALUES: set[NetworkMetricName] = {
    "active_lanes",
    "active_outlets_served",
    "active_skus",
    "agencies_or_sites",
    "applications_or_policies",
    "customs_declarations",
    "deliveries_made",
    "deliveries_received",
    "dispatches",
    "drivers",
    "fleet_size",
    "inspections_or_declarations",
    "lots_consolidated",
    "orders_dispatched",
    "outlets",
    "pallet_capacity",
    "picks",
    "purchase_orders_placed",
    "purchase_orders_received",
    "receipts",
    "regions_served",
    "sales_orders",
    "shipments",
    "sites",
    "suppliers_sourced_from",
    "trade_countries",
}


def check_network_metric_name(value: str) -> NetworkMetricName:
    if value in NETWORK_METRIC_NAME_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(NetworkMetricName, value)
