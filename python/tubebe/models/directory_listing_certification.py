# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.directory_listing_certification_status import (
    DirectoryListingCertificationStatus,
    check_directory_listing_certification_status,
)

T = TypeVar("T", bound="DirectoryListingCertification")


@_attrs_define
class DirectoryListingCertification:
    certificate_id: str
    status: DirectoryListingCertificationStatus
    valid_until: datetime.datetime
    href: str
    """ The public certificate record (verify its signature there). """

    def to_dict(self) -> dict[str, Any]:
        certificate_id = self.certificate_id

        status: str = self.status

        valid_until = self.valid_until.isoformat()

        href = self.href

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "certificate_id": certificate_id,
                "status": status,
                "valid_until": valid_until,
                "href": href,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        certificate_id = d.pop("certificate_id")

        status = check_directory_listing_certification_status(d.pop("status"))

        valid_until = datetime.datetime.fromisoformat(d.pop("valid_until"))

        href = d.pop("href")

        directory_listing_certification = cls(
            certificate_id=certificate_id,
            status=status,
            valid_until=valid_until,
            href=href,
        )

        return directory_listing_certification
