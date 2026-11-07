# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

PartnerSoftwareCapabilitiesDeploymentModelsItem = Literal[
    "hosted", "hybrid", "on_premise"
]

PARTNER_SOFTWARE_CAPABILITIES_DEPLOYMENT_MODELS_ITEM_VALUES: set[
    PartnerSoftwareCapabilitiesDeploymentModelsItem
] = {
    "hosted",
    "hybrid",
    "on_premise",
}


def check_partner_software_capabilities_deployment_models_item(
    value: str,
) -> PartnerSoftwareCapabilitiesDeploymentModelsItem:
    if value in PARTNER_SOFTWARE_CAPABILITIES_DEPLOYMENT_MODELS_ITEM_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(PartnerSoftwareCapabilitiesDeploymentModelsItem, value)
