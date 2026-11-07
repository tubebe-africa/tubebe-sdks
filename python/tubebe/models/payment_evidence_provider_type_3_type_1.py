# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

PaymentEvidenceProviderType3Type1 = Literal[
    "daraja", "jenga", "paystack", "pesalink", "simulated"
]

PAYMENT_EVIDENCE_PROVIDER_TYPE_3_TYPE_1_VALUES: set[
    PaymentEvidenceProviderType3Type1
] = {
    "daraja",
    "jenga",
    "paystack",
    "pesalink",
    "simulated",
}


def check_payment_evidence_provider_type_3_type_1(
    value: str,
) -> PaymentEvidenceProviderType3Type1:
    if value in PAYMENT_EVIDENCE_PROVIDER_TYPE_3_TYPE_1_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(PaymentEvidenceProviderType3Type1, value)
