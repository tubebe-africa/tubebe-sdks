# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

FiscalBranchSolutionModeType3Type1 = Literal["live", "off", "sandbox", "simulated"]

FISCAL_BRANCH_SOLUTION_MODE_TYPE_3_TYPE_1_VALUES: set[
    FiscalBranchSolutionModeType3Type1
] = {
    "live",
    "off",
    "sandbox",
    "simulated",
}


def check_fiscal_branch_solution_mode_type_3_type_1(
    value: str,
) -> FiscalBranchSolutionModeType3Type1:
    if value in FISCAL_BRANCH_SOLUTION_MODE_TYPE_3_TYPE_1_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(FiscalBranchSolutionModeType3Type1, value)
