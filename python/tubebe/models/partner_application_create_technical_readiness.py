# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

PartnerApplicationCreateTechnicalReadiness = Literal[
    "api_ready", "concept", "needs_integration_help", "unsure"
]

PARTNER_APPLICATION_CREATE_TECHNICAL_READINESS_VALUES: set[
    PartnerApplicationCreateTechnicalReadiness
] = {
    "api_ready",
    "concept",
    "needs_integration_help",
    "unsure",
}


def check_partner_application_create_technical_readiness(
    value: str,
) -> PartnerApplicationCreateTechnicalReadiness:
    if value in PARTNER_APPLICATION_CREATE_TECHNICAL_READINESS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(PartnerApplicationCreateTechnicalReadiness, value)
