# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="ComplianceCredentialUpdate")


@_attrs_define
class ComplianceCredentialUpdate:
    """A renewal. The kind and number are the credential's identity and never change."""

    issuer: str | Unset = UNSET
    valid_from: datetime.date | Unset = UNSET
    expires_on: datetime.date | Unset = UNSET
    evidence_file_id: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        issuer = self.issuer

        valid_from: str | Unset = UNSET
        if not isinstance(self.valid_from, Unset):
            valid_from = self.valid_from.isoformat()

        expires_on: str | Unset = UNSET
        if not isinstance(self.expires_on, Unset):
            expires_on = self.expires_on.isoformat()

        evidence_file_id = self.evidence_file_id

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if issuer is not UNSET:
            field_dict["issuer"] = issuer
        if valid_from is not UNSET:
            field_dict["valid_from"] = valid_from
        if expires_on is not UNSET:
            field_dict["expires_on"] = expires_on
        if evidence_file_id is not UNSET:
            field_dict["evidence_file_id"] = evidence_file_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        issuer = d.pop("issuer", UNSET)

        _valid_from = d.pop("valid_from", UNSET)
        valid_from: datetime.date | Unset
        if isinstance(_valid_from, Unset):
            valid_from = UNSET
        else:
            valid_from = datetime.date.fromisoformat(_valid_from)

        _expires_on = d.pop("expires_on", UNSET)
        expires_on: datetime.date | Unset
        if isinstance(_expires_on, Unset):
            expires_on = UNSET
        else:
            expires_on = datetime.date.fromisoformat(_expires_on)

        evidence_file_id = d.pop("evidence_file_id", UNSET)

        compliance_credential_update = cls(
            issuer=issuer,
            valid_from=valid_from,
            expires_on=expires_on,
            evidence_file_id=evidence_file_id,
        )

        return compliance_credential_update
