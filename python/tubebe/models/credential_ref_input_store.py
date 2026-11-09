# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

CredentialRefInputStore = Literal[
    "connector_config",
    "customer_vault",
    "integration_platform",
    "oauth_grant",
    "os_keychain",
    "other",
]

CREDENTIAL_REF_INPUT_STORE_VALUES: set[CredentialRefInputStore] = {
    "connector_config",
    "customer_vault",
    "integration_platform",
    "oauth_grant",
    "os_keychain",
    "other",
}


def check_credential_ref_input_store(value: str) -> CredentialRefInputStore:
    if value in CREDENTIAL_REF_INPUT_STORE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(CredentialRefInputStore, value)
