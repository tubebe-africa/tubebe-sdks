# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ContactRefType = Literal["location", "organization_contact"]

CONTACT_REF_TYPE_VALUES: set[ContactRefType] = {
    "location",
    "organization_contact",
}


def check_contact_ref_type(value: str) -> ContactRefType:
    if value in CONTACT_REF_TYPE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ContactRefType, value)
