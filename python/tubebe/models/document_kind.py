# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

DocumentKind = Literal[
    "afa_export_certificate",
    "air_waybill",
    "bill_of_lading",
    "certificate_of_origin",
    "commercial_invoice",
    "eur1",
    "export_permit",
    "mrl_test_report",
    "other",
    "packing_list",
    "phytosanitary_certificate",
]

DOCUMENT_KIND_VALUES: set[DocumentKind] = {
    "afa_export_certificate",
    "air_waybill",
    "bill_of_lading",
    "certificate_of_origin",
    "commercial_invoice",
    "eur1",
    "export_permit",
    "mrl_test_report",
    "other",
    "packing_list",
    "phytosanitary_certificate",
}


def check_document_kind(value: str) -> DocumentKind:
    if value in DOCUMENT_KIND_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(DocumentKind, value)
