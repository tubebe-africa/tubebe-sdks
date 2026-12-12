# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

FiscalBranchSolutionModeType1 = Literal["live", "off", "sandbox", "simulated"]

FISCAL_BRANCH_SOLUTION_MODE_TYPE_1_VALUES: set[FiscalBranchSolutionModeType1] = {
    "live",
    "off",
    "sandbox",
    "simulated",
}


def check_fiscal_branch_solution_mode_type_1(
    value: str,
) -> FiscalBranchSolutionModeType1:
    if value in FISCAL_BRANCH_SOLUTION_MODE_TYPE_1_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(FiscalBranchSolutionModeType1, value)
