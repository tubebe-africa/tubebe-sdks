# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ConsentGrantGrantedVia = Literal["demo_seed", "workspace"]

CONSENT_GRANT_GRANTED_VIA_VALUES: set[ConsentGrantGrantedVia] = {
    "demo_seed",
    "workspace",
}


def check_consent_grant_granted_via(value: str) -> ConsentGrantGrantedVia:
    if value in CONSENT_GRANT_GRANTED_VIA_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ConsentGrantGrantedVia, value)
