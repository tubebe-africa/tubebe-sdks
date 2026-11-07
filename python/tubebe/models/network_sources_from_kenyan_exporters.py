# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

NetworkSourcesFromKenyanExporters = Literal["no", "planning", "yes"]

NETWORK_SOURCES_FROM_KENYAN_EXPORTERS_VALUES: set[NetworkSourcesFromKenyanExporters] = {
    "no",
    "planning",
    "yes",
}


def check_network_sources_from_kenyan_exporters(
    value: str,
) -> NetworkSourcesFromKenyanExporters:
    if value in NETWORK_SOURCES_FROM_KENYAN_EXPORTERS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(NetworkSourcesFromKenyanExporters, value)
