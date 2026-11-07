# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

RfiRoleAnswersFeaturesAdditionalProperty = Literal["maybe", "no", "yes"]

RFI_ROLE_ANSWERS_FEATURES_ADDITIONAL_PROPERTY_VALUES: set[
    RfiRoleAnswersFeaturesAdditionalProperty
] = {
    "maybe",
    "no",
    "yes",
}


def check_rfi_role_answers_features_additional_property(
    value: str,
) -> RfiRoleAnswersFeaturesAdditionalProperty:
    if value in RFI_ROLE_ANSWERS_FEATURES_ADDITIONAL_PROPERTY_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(RfiRoleAnswersFeaturesAdditionalProperty, value)
