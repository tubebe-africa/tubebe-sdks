# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ListPaymentDestinationsStatus = Literal["active", "retired"]

LIST_PAYMENT_DESTINATIONS_STATUS_VALUES: set[ListPaymentDestinationsStatus] = {
    "active",
    "retired",
}


def check_list_payment_destinations_status(value: str) -> ListPaymentDestinationsStatus:
    if value in LIST_PAYMENT_DESTINATIONS_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ListPaymentDestinationsStatus, value)
