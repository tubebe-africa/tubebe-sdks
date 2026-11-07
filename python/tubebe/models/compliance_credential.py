# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import (
    Any,
    Literal,
    TypeVar,
    cast,
)

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.compliance_credential_status import (
    ComplianceCredentialStatus,
    check_compliance_credential_status,
)
from ..models.compliance_credential_validity import (
    ComplianceCredentialValidity,
    check_compliance_credential_validity,
)
from ..models.compliance_credential_verification_status import (
    ComplianceCredentialVerificationStatus,
    check_compliance_credential_verification_status,
)
from ..models.compliance_credential_verified_by_source_type_1 import (
    ComplianceCredentialVerifiedBySourceType1,
    check_compliance_credential_verified_by_source_type_1,
)
from ..models.compliance_credential_verified_by_source_type_2_type_1 import (
    ComplianceCredentialVerifiedBySourceType2Type1,
    check_compliance_credential_verified_by_source_type_2_type_1,
)
from ..models.compliance_credential_verified_by_source_type_3_type_1 import (
    ComplianceCredentialVerifiedBySourceType3Type1,
    check_compliance_credential_verified_by_source_type_3_type_1,
)
from ..models.credential_kind import CredentialKind, check_credential_kind
from ..types import UNSET, Unset

T = TypeVar("T", bound="ComplianceCredential")


@_attrs_define
class ComplianceCredential:
    """A compliance credential: its number, issuer, validity and evidence. validity is computed when read (valid, expiring
    within 30 days, expired, withdrawn). verification_status says whether an integration with the named issuer's
    register (verified_by_source) has checked it; it is unverified until one does.

    """

    id: str
    object_: Literal["compliance_credential"]
    kind: CredentialKind
    number: str
    expires_on: datetime.date
    status: ComplianceCredentialStatus
    validity: ComplianceCredentialValidity
    verification_status: ComplianceCredentialVerificationStatus
    created_at: datetime.datetime
    updated_at: datetime.datetime
    issuer: None | str | Unset = UNSET
    origin_id: None | str | Unset = UNSET
    valid_from: datetime.date | None | Unset = UNSET
    evidence_file_id: None | str | Unset = UNSET
    withdrawn_reason: None | str | Unset = UNSET
    verified_by_source: (
        ComplianceCredentialVerifiedBySourceType1
        | ComplianceCredentialVerifiedBySourceType2Type1
        | ComplianceCredentialVerifiedBySourceType3Type1
        | None
        | Unset
    ) = UNSET
    verified_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        object_ = self.object_

        kind: str = self.kind

        number = self.number

        expires_on = self.expires_on.isoformat()

        status: str = self.status

        validity: str = self.validity

        verification_status: str = self.verification_status

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        issuer: None | str | Unset
        if isinstance(self.issuer, Unset):
            issuer = UNSET
        else:
            issuer = self.issuer

        origin_id: None | str | Unset
        if isinstance(self.origin_id, Unset):
            origin_id = UNSET
        else:
            origin_id = self.origin_id

        valid_from: None | str | Unset
        if isinstance(self.valid_from, Unset):
            valid_from = UNSET
        elif isinstance(self.valid_from, datetime.date):
            valid_from = self.valid_from.isoformat()
        else:
            valid_from = self.valid_from

        evidence_file_id: None | str | Unset
        if isinstance(self.evidence_file_id, Unset):
            evidence_file_id = UNSET
        else:
            evidence_file_id = self.evidence_file_id

        withdrawn_reason: None | str | Unset
        if isinstance(self.withdrawn_reason, Unset):
            withdrawn_reason = UNSET
        else:
            withdrawn_reason = self.withdrawn_reason

        verified_by_source: None | str | Unset
        if isinstance(self.verified_by_source, Unset):
            verified_by_source = UNSET
        elif (
            isinstance(self.verified_by_source, str)
            or isinstance(self.verified_by_source, str)
            or isinstance(self.verified_by_source, str)
        ):
            verified_by_source = self.verified_by_source
        else:
            verified_by_source = self.verified_by_source

        verified_at: None | str | Unset
        if isinstance(self.verified_at, Unset):
            verified_at = UNSET
        elif isinstance(self.verified_at, datetime.datetime):
            verified_at = self.verified_at.isoformat()
        else:
            verified_at = self.verified_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "object": object_,
                "kind": kind,
                "number": number,
                "expires_on": expires_on,
                "status": status,
                "validity": validity,
                "verification_status": verification_status,
                "created_at": created_at,
                "updated_at": updated_at,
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
        if withdrawn_reason is not UNSET:
            field_dict["withdrawn_reason"] = withdrawn_reason
        if verified_by_source is not UNSET:
            field_dict["verified_by_source"] = verified_by_source
        if verified_at is not UNSET:
            field_dict["verified_at"] = verified_at

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        object_ = cast(Literal["compliance_credential"], d.pop("object"))
        if object_ != "compliance_credential":
            raise ValueError(
                f"object must match const 'compliance_credential', got '{object_}'"
            )

        kind = check_credential_kind(d.pop("kind"))

        number = d.pop("number")

        expires_on = datetime.date.fromisoformat(d.pop("expires_on"))

        status = check_compliance_credential_status(d.pop("status"))

        validity = check_compliance_credential_validity(d.pop("validity"))

        verification_status = check_compliance_credential_verification_status(
            d.pop("verification_status")
        )

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        def _parse_issuer(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        issuer = _parse_issuer(d.pop("issuer", UNSET))

        def _parse_origin_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        origin_id = _parse_origin_id(d.pop("origin_id", UNSET))

        def _parse_valid_from(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_nullable_date_type_0 = datetime.date.fromisoformat(
                    data
                )

                return componentsschemas_nullable_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        valid_from = _parse_valid_from(d.pop("valid_from", UNSET))

        def _parse_evidence_file_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        evidence_file_id = _parse_evidence_file_id(d.pop("evidence_file_id", UNSET))

        def _parse_withdrawn_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        withdrawn_reason = _parse_withdrawn_reason(d.pop("withdrawn_reason", UNSET))

        def _parse_verified_by_source(
            data: object,
        ) -> (
            ComplianceCredentialVerifiedBySourceType1
            | ComplianceCredentialVerifiedBySourceType2Type1
            | ComplianceCredentialVerifiedBySourceType3Type1
            | None
            | Unset
        ):
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                verified_by_source_type_1 = (
                    check_compliance_credential_verified_by_source_type_1(data)
                )

                return verified_by_source_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                verified_by_source_type_2_type_1 = (
                    check_compliance_credential_verified_by_source_type_2_type_1(data)
                )

                return verified_by_source_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                verified_by_source_type_3_type_1 = (
                    check_compliance_credential_verified_by_source_type_3_type_1(data)
                )

                return verified_by_source_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                ComplianceCredentialVerifiedBySourceType1
                | ComplianceCredentialVerifiedBySourceType2Type1
                | ComplianceCredentialVerifiedBySourceType3Type1
                | None
                | Unset,
                data,
            )

        verified_by_source = _parse_verified_by_source(
            d.pop("verified_by_source", UNSET)
        )

        def _parse_verified_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_nullable_timestamp_type_0 = (
                    datetime.datetime.fromisoformat(data)
                )

                return componentsschemas_nullable_timestamp_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        verified_at = _parse_verified_at(d.pop("verified_at", UNSET))

        compliance_credential = cls(
            id=id,
            object_=object_,
            kind=kind,
            number=number,
            expires_on=expires_on,
            status=status,
            validity=validity,
            verification_status=verification_status,
            created_at=created_at,
            updated_at=updated_at,
            issuer=issuer,
            origin_id=origin_id,
            valid_from=valid_from,
            evidence_file_id=evidence_file_id,
            withdrawn_reason=withdrawn_reason,
            verified_by_source=verified_by_source,
            verified_at=verified_at,
        )

        compliance_credential.additional_properties = d
        return compliance_credential

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
