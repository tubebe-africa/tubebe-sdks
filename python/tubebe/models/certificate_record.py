# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import (
    TYPE_CHECKING,
    Any,
    Literal,
    TypeVar,
    cast,
)

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.certificate_record_env import (
    CertificateRecordEnv,
    check_certificate_record_env,
)
from ..models.certificate_record_mark import (
    CertificateRecordMark,
    check_certificate_record_mark,
)
from ..models.certificate_record_status import (
    CertificateRecordStatus,
    check_certificate_record_status,
)
from ..models.certificate_record_status_reason import (
    CertificateRecordStatusReason,
    check_certificate_record_status_reason,
)
from ..models.certification_profile import (
    CertificationProfile,
    check_certification_profile,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.certificate_record_publisher import CertificateRecordPublisher
    from ..models.certificate_seal import CertificateSeal


T = TypeVar("T", bound="CertificateRecord")


@_attrs_define
class CertificateRecord:
    """The public verification record of an issued certificate (ADR-P4 section 5): the source of truth for its status. A
    signature says only what was true when it was made: check status here. Never evidence, reviewers or requesters.

    """

    object_: Literal["certificate_record"]
    id: str
    status: CertificateRecordStatus
    env: CertificateRecordEnv
    listing_id: str
    revision_id: str
    content_digest: str
    version_digest: str
    scopes: list[str]
    profile: list[CertificationProfile]
    controls_catalogue: str
    issued_at: datetime.datetime
    valid_until: datetime.datetime
    probation: bool
    probation_until: datetime.datetime
    seal: CertificateSeal
    """ A detached JWS (ADR-P6): verify jws over the claims bytes (claims is their base64url) with the key named kid
    from GET /directory/certification-keys. """
    verify: str
    publisher: CertificateRecordPublisher | Unset = UNSET
    revoked_at: datetime.datetime | Unset = UNSET
    status_reason: CertificateRecordStatusReason | Unset = UNSET
    mark: CertificateRecordMark | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_

        id = self.id

        status: str = self.status

        env: str = self.env

        listing_id = self.listing_id

        revision_id = self.revision_id

        content_digest = self.content_digest

        version_digest = self.version_digest

        scopes = self.scopes

        profile = []
        for profile_item_data in self.profile:
            profile_item: str = profile_item_data
            profile.append(profile_item)

        controls_catalogue = self.controls_catalogue

        issued_at = self.issued_at.isoformat()

        valid_until = self.valid_until.isoformat()

        probation = self.probation

        probation_until = self.probation_until.isoformat()

        seal = self.seal.to_dict()

        verify = self.verify

        publisher: dict[str, Any] | Unset = UNSET
        if not isinstance(self.publisher, Unset):
            publisher = self.publisher.to_dict()

        revoked_at: str | Unset = UNSET
        if not isinstance(self.revoked_at, Unset):
            revoked_at = self.revoked_at.isoformat()

        status_reason: str | Unset = UNSET
        if not isinstance(self.status_reason, Unset):
            status_reason = self.status_reason

        mark: str | Unset = UNSET
        if not isinstance(self.mark, Unset):
            mark = self.mark

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "object": object_,
                "id": id,
                "status": status,
                "env": env,
                "listing_id": listing_id,
                "revision_id": revision_id,
                "content_digest": content_digest,
                "version_digest": version_digest,
                "scopes": scopes,
                "profile": profile,
                "controls_catalogue": controls_catalogue,
                "issued_at": issued_at,
                "valid_until": valid_until,
                "probation": probation,
                "probation_until": probation_until,
                "seal": seal,
                "verify": verify,
            }
        )
        if publisher is not UNSET:
            field_dict["publisher"] = publisher
        if revoked_at is not UNSET:
            field_dict["revoked_at"] = revoked_at
        if status_reason is not UNSET:
            field_dict["status_reason"] = status_reason
        if mark is not UNSET:
            field_dict["mark"] = mark

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.certificate_record_publisher import (
            CertificateRecordPublisher,
        )
        from ..models.certificate_seal import CertificateSeal

        d = dict(src_dict)
        object_ = cast(Literal["certificate_record"], d.pop("object"))
        if object_ != "certificate_record":
            raise ValueError(
                f"object must match const 'certificate_record', got '{object_}'"
            )

        id = d.pop("id")

        status = check_certificate_record_status(d.pop("status"))

        env = check_certificate_record_env(d.pop("env"))

        listing_id = d.pop("listing_id")

        revision_id = d.pop("revision_id")

        content_digest = d.pop("content_digest")

        version_digest = d.pop("version_digest")

        scopes = cast(list[str], d.pop("scopes"))

        profile = []
        _profile = d.pop("profile")
        for profile_item_data in _profile:
            profile_item = check_certification_profile(profile_item_data)

            profile.append(profile_item)

        controls_catalogue = d.pop("controls_catalogue")

        issued_at = datetime.datetime.fromisoformat(d.pop("issued_at"))

        valid_until = datetime.datetime.fromisoformat(d.pop("valid_until"))

        probation = d.pop("probation")

        probation_until = datetime.datetime.fromisoformat(d.pop("probation_until"))

        seal = CertificateSeal.from_dict(d.pop("seal"))

        verify = d.pop("verify")

        _publisher = d.pop("publisher", UNSET)
        publisher: CertificateRecordPublisher | Unset
        if isinstance(_publisher, Unset):
            publisher = UNSET
        else:
            publisher = CertificateRecordPublisher.from_dict(_publisher)

        _revoked_at = d.pop("revoked_at", UNSET)
        revoked_at: datetime.datetime | Unset
        if isinstance(_revoked_at, Unset):
            revoked_at = UNSET
        else:
            revoked_at = datetime.datetime.fromisoformat(_revoked_at)

        _status_reason = d.pop("status_reason", UNSET)
        status_reason: CertificateRecordStatusReason | Unset
        if isinstance(_status_reason, Unset):
            status_reason = UNSET
        else:
            status_reason = check_certificate_record_status_reason(_status_reason)

        _mark = d.pop("mark", UNSET)
        mark: CertificateRecordMark | Unset
        if isinstance(_mark, Unset):
            mark = UNSET
        else:
            mark = check_certificate_record_mark(_mark)

        certificate_record = cls(
            object_=object_,
            id=id,
            status=status,
            env=env,
            listing_id=listing_id,
            revision_id=revision_id,
            content_digest=content_digest,
            version_digest=version_digest,
            scopes=scopes,
            profile=profile,
            controls_catalogue=controls_catalogue,
            issued_at=issued_at,
            valid_until=valid_until,
            probation=probation,
            probation_until=probation_until,
            seal=seal,
            verify=verify,
            publisher=publisher,
            revoked_at=revoked_at,
            status_reason=status_reason,
            mark=mark,
        )

        return certificate_record
