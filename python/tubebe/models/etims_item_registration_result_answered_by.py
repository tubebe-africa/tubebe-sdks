# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

EtimsItemRegistrationResultAnsweredBy = Literal["kra_sandbox", "simulated"]

ETIMS_ITEM_REGISTRATION_RESULT_ANSWERED_BY_VALUES: set[
    EtimsItemRegistrationResultAnsweredBy
] = {
    "kra_sandbox",
    "simulated",
}


def check_etims_item_registration_result_answered_by(
    value: str,
) -> EtimsItemRegistrationResultAnsweredBy:
    if value in ETIMS_ITEM_REGISTRATION_RESULT_ANSWERED_BY_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(EtimsItemRegistrationResultAnsweredBy, value)
