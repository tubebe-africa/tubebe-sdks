# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ListBatchProblemReportsRole = Literal["brand", "reporter"]

LIST_BATCH_PROBLEM_REPORTS_ROLE_VALUES: set[ListBatchProblemReportsRole] = {
    "brand",
    "reporter",
}


def check_list_batch_problem_reports_role(value: str) -> ListBatchProblemReportsRole:
    if value in LIST_BATCH_PROBLEM_REPORTS_ROLE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ListBatchProblemReportsRole, value)
