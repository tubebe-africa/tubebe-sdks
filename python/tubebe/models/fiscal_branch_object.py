# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

FiscalBranchObject = Literal["fiscal_branch"]

FISCAL_BRANCH_OBJECT_VALUES: set[FiscalBranchObject] = {
    "fiscal_branch",
}


def check_fiscal_branch_object(value: str) -> FiscalBranchObject:
    if value in FISCAL_BRANCH_OBJECT_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(FiscalBranchObject, value)
