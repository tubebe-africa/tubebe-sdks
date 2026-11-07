# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ConnectionCertificateStatus = Literal[
    "certified", "expired", "none", "revoked", "suspended"
]

CONNECTION_CERTIFICATE_STATUS_VALUES: set[ConnectionCertificateStatus] = {
    "certified",
    "expired",
    "none",
    "revoked",
    "suspended",
}


def check_connection_certificate_status(value: str) -> ConnectionCertificateStatus:
    if value in CONNECTION_CERTIFICATE_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ConnectionCertificateStatus, value)
