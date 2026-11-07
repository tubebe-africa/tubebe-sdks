# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.credential_kind import CredentialKind, check_credential_kind
from ..types import UNSET, Unset

T = TypeVar("T", bound="ComplianceCredentialCreate")


@_attrs_define
class ComplianceCredentialCreate:
    kind: CredentialKind
    number: str
    """ For globalgap_certificate, the 13-digit GGN. """
    expires_on: datetime.date
    issuer: str | Unset = UNSET
    origin_id: str | Unset = UNSET
    """ The origin it covers (a producer group's certificate). """
    valid_from: datetime.date | Unset = UNSET
    evidence_file_id: str | Unset = UNSET
    """ An upload of purpose compliance_evidence (POST /files?purpose=compliance_evidence). """

    def to_dict(self) -> dict[str, Any]:
        kind: str = self.kind

        number = self.number

        expires_on = self.expires_on.isoformat()

        issuer = self.issuer

        origin_id = self.origin_id

        valid_from: str | Unset = UNSET
        if not isinstance(self.valid_from, Unset):
            valid_from = self.valid_from.isoformat()

        evidence_file_id = self.evidence_file_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "kind": kind,
                "number": number,
                "expires_on": expires_on,
            }
        )
        if issuer is not UNSET:
            field_dict["issuer"] = issuer
        if origin_id is not UNSET:
            field_dict["origin_id"] = origin_id
        if valid_from is not UNSET:
            field_dict["valid_from"] = valid_from
        if evidence_file_id is not UNSET:
            field_dict["evidence_file_id"] = evidence_file_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        kind = check_credential_kind(d.pop("kind"))

        number = d.pop("number")

        expires_on = datetime.date.fromisoformat(d.pop("expires_on"))

        issuer = d.pop("issuer", UNSET)

        origin_id = d.pop("origin_id", UNSET)

        _valid_from = d.pop("valid_from", UNSET)
        valid_from: datetime.date | Unset
        if isinstance(_valid_from, Unset):
            valid_from = UNSET
        else:
            valid_from = datetime.date.fromisoformat(_valid_from)

        evidence_file_id = d.pop("evidence_file_id", UNSET)

        compliance_credential_create = cls(
            kind=kind,
            number=number,
            expires_on=expires_on,
            issuer=issuer,
            origin_id=origin_id,
            valid_from=valid_from,
            evidence_file_id=evidence_file_id,
        )

        return compliance_credential_create
