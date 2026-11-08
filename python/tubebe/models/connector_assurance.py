# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ConnectorAssurance = Literal["certified", "tested_by_tubebe"]

CONNECTOR_ASSURANCE_VALUES: set[ConnectorAssurance] = {
    "certified",
    "tested_by_tubebe",
}


def check_connector_assurance(value: str) -> ConnectorAssurance:
    if value in CONNECTOR_ASSURANCE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ConnectorAssurance, value)
