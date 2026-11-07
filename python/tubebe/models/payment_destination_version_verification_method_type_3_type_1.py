# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

PaymentDestinationVersionVerificationMethodType3Type1 = Literal[
    "bank_letter", "kyb_link", "registered_name_match", "statement_header"
]

PAYMENT_DESTINATION_VERSION_VERIFICATION_METHOD_TYPE_3_TYPE_1_VALUES: set[
    PaymentDestinationVersionVerificationMethodType3Type1
] = {
    "bank_letter",
    "kyb_link",
    "registered_name_match",
    "statement_header",
}


def check_payment_destination_version_verification_method_type_3_type_1(
    value: str,
) -> PaymentDestinationVersionVerificationMethodType3Type1:
    if value in PAYMENT_DESTINATION_VERSION_VERIFICATION_METHOD_TYPE_3_TYPE_1_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(PaymentDestinationVersionVerificationMethodType3Type1, value)
