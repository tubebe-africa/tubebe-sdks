# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.connection_certificate_status import (
    ConnectionCertificateStatus,
    check_connection_certificate_status,
)

T = TypeVar("T", bound="ConnectionCertificate")


@_attrs_define
class ConnectionCertificate:
    """The certificate of the partner listing a connection names (`partner_listing_id`), as anyone can check it on the
    developer portal: read live on every request (a suspension or revocation shows on the next read), never cached. Only
    the public certificate record's fields, never review notes, evidence or anything else of the partner's. Present only
    while `certificate_verification_enabled` is on for your organisation and the connection names a listing; absent
    otherwise. The current certificate is the one in force (certified or suspended), else the latest one issued.
    `status: none` (every other field null): the listing has no certificate in force and none was ever issued.

    """

    id: None | str
    status: ConnectionCertificateStatus
    """ certified: in force. suspended: not in force while Tubebe investigates. revoked: withdrawn for good.
    expired: past valid_until. none: never certified. Clients must tolerate new values. """
    valid_until: datetime.datetime | None
    probation_until: datetime.datetime | None
    """ The end of the first 30 days after issue (DS-230). """
    check_url: None | str
    """ The public "Check a certificate" page: https://developers.tubebe.africa/certificates/{id}. """

    def to_dict(self) -> dict[str, Any]:
        id: None | str
        id = self.id

        status: str = self.status

        valid_until: None | str
        if isinstance(self.valid_until, datetime.datetime):
            valid_until = self.valid_until.isoformat()
        else:
            valid_until = self.valid_until

        probation_until: None | str
        if isinstance(self.probation_until, datetime.datetime):
            probation_until = self.probation_until.isoformat()
        else:
            probation_until = self.probation_until

        check_url: None | str
        check_url = self.check_url

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "status": status,
                "valid_until": valid_until,
                "probation_until": probation_until,
                "check_url": check_url,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)

        def _parse_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        id = _parse_id(d.pop("id"))

        status = check_connection_certificate_status(d.pop("status"))

        def _parse_valid_until(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                valid_until_type_0 = datetime.datetime.fromisoformat(data)

                return valid_until_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        valid_until = _parse_valid_until(d.pop("valid_until"))

        def _parse_probation_until(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                probation_until_type_0 = datetime.datetime.fromisoformat(data)

                return probation_until_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        probation_until = _parse_probation_until(d.pop("probation_until"))

        def _parse_check_url(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        check_url = _parse_check_url(d.pop("check_url"))

        connection_certificate = cls(
            id=id,
            status=status,
            valid_until=valid_until,
            probation_until=probation_until,
            check_url=check_url,
        )

        return connection_certificate
