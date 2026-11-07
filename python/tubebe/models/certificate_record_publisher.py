# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

T = TypeVar("T", bound="CertificateRecordPublisher")


@_attrs_define
class CertificateRecordPublisher:
    legal_name: str
    country: str

    def to_dict(self) -> dict[str, Any]:
        legal_name = self.legal_name

        country = self.country

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "legal_name": legal_name,
                "country": country,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        legal_name = d.pop("legal_name")

        country = d.pop("country")

        certificate_record_publisher = cls(
            legal_name=legal_name,
            country=country,
        )

        return certificate_record_publisher
