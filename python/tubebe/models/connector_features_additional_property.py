# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ConnectorFeaturesAdditionalProperty = Literal[
    "not_applicable", "supported", "unsupported"
]

CONNECTOR_FEATURES_ADDITIONAL_PROPERTY_VALUES: set[
    ConnectorFeaturesAdditionalProperty
] = {
    "not_applicable",
    "supported",
    "unsupported",
}


def check_connector_features_additional_property(
    value: str,
) -> ConnectorFeaturesAdditionalProperty:
    if value in CONNECTOR_FEATURES_ADDITIONAL_PROPERTY_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ConnectorFeaturesAdditionalProperty, value)
