# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

CredentialKind = Literal[
    "afa_coffee_dealer_licence",
    "afa_hcd_export_licence",
    "afa_tea_export_licence",
    "brcgs",
    "fairtrade",
    "fssc_22000",
    "globalgap_certificate",
    "grasp",
    "haccp",
    "iso_22000",
    "kenyags",
    "kephis_exporter_registration",
    "organic",
    "other",
    "rainforest_alliance",
]

CREDENTIAL_KIND_VALUES: set[CredentialKind] = {
    "afa_coffee_dealer_licence",
    "afa_hcd_export_licence",
    "afa_tea_export_licence",
    "brcgs",
    "fairtrade",
    "fssc_22000",
    "globalgap_certificate",
    "grasp",
    "haccp",
    "iso_22000",
    "kenyags",
    "kephis_exporter_registration",
    "organic",
    "other",
    "rainforest_alliance",
}


def check_credential_kind(value: str) -> CredentialKind:
    if value in CREDENTIAL_KIND_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(CredentialKind, value)
