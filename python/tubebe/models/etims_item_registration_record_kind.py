# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

EtimsItemRegistrationRecordKind = Literal["operator", "self_service"]

ETIMS_ITEM_REGISTRATION_RECORD_KIND_VALUES: set[EtimsItemRegistrationRecordKind] = {
    "operator",
    "self_service",
}


def check_etims_item_registration_record_kind(
    value: str,
) -> EtimsItemRegistrationRecordKind:
    if value in ETIMS_ITEM_REGISTRATION_RECORD_KIND_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(EtimsItemRegistrationRecordKind, value)
