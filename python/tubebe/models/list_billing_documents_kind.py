# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ListBillingDocumentsKind = Literal["monthly", "threshold"]

LIST_BILLING_DOCUMENTS_KIND_VALUES: set[ListBillingDocumentsKind] = {
    "monthly",
    "threshold",
}


def check_list_billing_documents_kind(value: str) -> ListBillingDocumentsKind:
    if value in LIST_BILLING_DOCUMENTS_KIND_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ListBillingDocumentsKind, value)
