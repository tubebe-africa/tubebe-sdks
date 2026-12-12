# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

EtimsItemRegistrationRecordMode = Literal["sandbox", "simulated"]

ETIMS_ITEM_REGISTRATION_RECORD_MODE_VALUES: set[EtimsItemRegistrationRecordMode] = {
    "sandbox",
    "simulated",
}


def check_etims_item_registration_record_mode(
    value: str,
) -> EtimsItemRegistrationRecordMode:
    if value in ETIMS_ITEM_REGISTRATION_RECORD_MODE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(EtimsItemRegistrationRecordMode, value)
