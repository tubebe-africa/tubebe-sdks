# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

EtimsItemRegistrationItemOutcome = Literal[
    "existing", "not_sent", "refused", "registered", "unknown"
]

ETIMS_ITEM_REGISTRATION_ITEM_OUTCOME_VALUES: set[EtimsItemRegistrationItemOutcome] = {
    "existing",
    "not_sent",
    "refused",
    "registered",
    "unknown",
}


def check_etims_item_registration_item_outcome(
    value: str,
) -> EtimsItemRegistrationItemOutcome:
    if value in ETIMS_ITEM_REGISTRATION_ITEM_OUTCOME_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(EtimsItemRegistrationItemOutcome, value)
