# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

CredentialRefStore = Literal[
    "connector_config",
    "customer_vault",
    "integration_platform",
    "oauth_grant",
    "os_keychain",
    "other",
]

CREDENTIAL_REF_STORE_VALUES: set[CredentialRefStore] = {
    "connector_config",
    "customer_vault",
    "integration_platform",
    "oauth_grant",
    "os_keychain",
    "other",
}


def check_credential_ref_store(value: str) -> CredentialRefStore:
    if value in CREDENTIAL_REF_STORE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(CredentialRefStore, value)
