# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ConsignmentShareRecipientKind = Literal["link", "registered"]

CONSIGNMENT_SHARE_RECIPIENT_KIND_VALUES: set[ConsignmentShareRecipientKind] = {
    "link",
    "registered",
}


def check_consignment_share_recipient_kind(value: str) -> ConsignmentShareRecipientKind:
    if value in CONSIGNMENT_SHARE_RECIPIENT_KIND_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ConsignmentShareRecipientKind, value)
