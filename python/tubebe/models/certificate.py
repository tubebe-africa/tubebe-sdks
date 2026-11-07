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

from ..models.certificate_mark import CertificateMark, check_certificate_mark
from ..models.certificate_status import CertificateStatus, check_certificate_status
from ..models.certification_profile import (
    CertificationProfile,
    check_certification_profile,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.certificate_seal import CertificateSeal


T = TypeVar("T", bound="Certificate")


@_attrs_define
class Certificate:
    """An "Integration Certified" certificate of one listing revision, its solution version and its declared scopes. Issued
    by Tubebe with four-eyes, signed (ADR-P6), valid 12 months (DS-112), with a 30-day probation (DS-230). Suspension
    and revocation take effect at once. mark is the only certification mark: built_on_tubebe, while the certificate is
    in force (DS-327).

    """

    id: str
    object_: Literal["partner_certificate"]
    listing_id: str
    revision_id: str
    run_id: str
    content_digest: str
    version_digest: str
    scopes: list[str]
    profile: list[CertificationProfile]
    controls_catalogue: str
    status: CertificateStatus
    requested_at: datetime.datetime
    report_valid_until: datetime.datetime
    probation: bool
    version: int
    created_at: datetime.datetime
    updated_at: datetime.datetime
    decided_at: datetime.datetime | Unset = UNSET
    decision_reason_code: str | Unset = UNSET
    decision_reason: str | Unset = UNSET
    issued_at: datetime.datetime | Unset = UNSET
    valid_until: datetime.datetime | Unset = UNSET
    probation_until: datetime.datetime | Unset = UNSET
    status_reason_code: str | Unset = UNSET
    status_changed_at: datetime.datetime | Unset = UNSET
    revoked_at: datetime.datetime | Unset = UNSET
    mark: CertificateMark | Unset = UNSET
    seal: CertificateSeal | Unset = UNSET
    """ A detached JWS (ADR-P6): verify jws over the claims bytes (claims is their base64url) with the key named kid
    from GET /directory/certification-keys. """

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        object_ = self.object_

        listing_id = self.listing_id

        revision_id = self.revision_id

        run_id = self.run_id

        content_digest = self.content_digest

        version_digest = self.version_digest

        scopes = self.scopes

        profile = []
        for profile_item_data in self.profile:
            profile_item: str = profile_item_data
            profile.append(profile_item)

        controls_catalogue = self.controls_catalogue

        status: str = self.status

        requested_at = self.requested_at.isoformat()

        report_valid_until = self.report_valid_until.isoformat()

        probation = self.probation

        version = self.version

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        decided_at: str | Unset = UNSET
        if not isinstance(self.decided_at, Unset):
            decided_at = self.decided_at.isoformat()

        decision_reason_code = self.decision_reason_code

        decision_reason = self.decision_reason

        issued_at: str | Unset = UNSET
        if not isinstance(self.issued_at, Unset):
            issued_at = self.issued_at.isoformat()

        valid_until: str | Unset = UNSET
        if not isinstance(self.valid_until, Unset):
            valid_until = self.valid_until.isoformat()

        probation_until: str | Unset = UNSET
        if not isinstance(self.probation_until, Unset):
            probation_until = self.probation_until.isoformat()

        status_reason_code = self.status_reason_code

        status_changed_at: str | Unset = UNSET
        if not isinstance(self.status_changed_at, Unset):
            status_changed_at = self.status_changed_at.isoformat()

        revoked_at: str | Unset = UNSET
        if not isinstance(self.revoked_at, Unset):
            revoked_at = self.revoked_at.isoformat()

        mark: str | Unset = UNSET
        if not isinstance(self.mark, Unset):
            mark = self.mark

        seal: dict[str, Any] | Unset = UNSET
        if not isinstance(self.seal, Unset):
            seal = self.seal.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "object": object_,
                "listing_id": listing_id,
                "revision_id": revision_id,
                "run_id": run_id,
                "content_digest": content_digest,
                "version_digest": version_digest,
                "scopes": scopes,
                "profile": profile,
                "controls_catalogue": controls_catalogue,
                "status": status,
                "requested_at": requested_at,
                "report_valid_until": report_valid_until,
                "probation": probation,
                "version": version,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )
        if decided_at is not UNSET:
            field_dict["decided_at"] = decided_at
        if decision_reason_code is not UNSET:
            field_dict["decision_reason_code"] = decision_reason_code
        if decision_reason is not UNSET:
            field_dict["decision_reason"] = decision_reason
        if issued_at is not UNSET:
            field_dict["issued_at"] = issued_at
        if valid_until is not UNSET:
            field_dict["valid_until"] = valid_until
        if probation_until is not UNSET:
            field_dict["probation_until"] = probation_until
        if status_reason_code is not UNSET:
            field_dict["status_reason_code"] = status_reason_code
        if status_changed_at is not UNSET:
            field_dict["status_changed_at"] = status_changed_at
        if revoked_at is not UNSET:
            field_dict["revoked_at"] = revoked_at
        if mark is not UNSET:
            field_dict["mark"] = mark
        if seal is not UNSET:
            field_dict["seal"] = seal

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.certificate_seal import CertificateSeal

        d = dict(src_dict)
        id = d.pop("id")

        object_ = cast(Literal["partner_certificate"], d.pop("object"))
        if object_ != "partner_certificate":
            raise ValueError(
                f"object must match const 'partner_certificate', got '{object_}'"
            )

        listing_id = d.pop("listing_id")

        revision_id = d.pop("revision_id")

        run_id = d.pop("run_id")

        content_digest = d.pop("content_digest")

        version_digest = d.pop("version_digest")

        scopes = cast(list[str], d.pop("scopes"))

        profile = []
        _profile = d.pop("profile")
        for profile_item_data in _profile:
            profile_item = check_certification_profile(profile_item_data)

            profile.append(profile_item)

        controls_catalogue = d.pop("controls_catalogue")

        status = check_certificate_status(d.pop("status"))

        requested_at = datetime.datetime.fromisoformat(d.pop("requested_at"))

        report_valid_until = datetime.datetime.fromisoformat(
            d.pop("report_valid_until")
        )

        probation = d.pop("probation")

        version = d.pop("version")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        _decided_at = d.pop("decided_at", UNSET)
        decided_at: datetime.datetime | Unset
        if isinstance(_decided_at, Unset):
            decided_at = UNSET
        else:
            decided_at = datetime.datetime.fromisoformat(_decided_at)

        decision_reason_code = d.pop("decision_reason_code", UNSET)

        decision_reason = d.pop("decision_reason", UNSET)

        _issued_at = d.pop("issued_at", UNSET)
        issued_at: datetime.datetime | Unset
        if isinstance(_issued_at, Unset):
            issued_at = UNSET
        else:
            issued_at = datetime.datetime.fromisoformat(_issued_at)

        _valid_until = d.pop("valid_until", UNSET)
        valid_until: datetime.datetime | Unset
        if isinstance(_valid_until, Unset):
            valid_until = UNSET
        else:
            valid_until = datetime.datetime.fromisoformat(_valid_until)

        _probation_until = d.pop("probation_until", UNSET)
        probation_until: datetime.datetime | Unset
        if isinstance(_probation_until, Unset):
            probation_until = UNSET
        else:
            probation_until = datetime.datetime.fromisoformat(_probation_until)

        status_reason_code = d.pop("status_reason_code", UNSET)

        _status_changed_at = d.pop("status_changed_at", UNSET)
        status_changed_at: datetime.datetime | Unset
        if isinstance(_status_changed_at, Unset):
            status_changed_at = UNSET
        else:
            status_changed_at = datetime.datetime.fromisoformat(_status_changed_at)

        _revoked_at = d.pop("revoked_at", UNSET)
        revoked_at: datetime.datetime | Unset
        if isinstance(_revoked_at, Unset):
            revoked_at = UNSET
        else:
            revoked_at = datetime.datetime.fromisoformat(_revoked_at)

        _mark = d.pop("mark", UNSET)
        mark: CertificateMark | Unset
        if isinstance(_mark, Unset):
            mark = UNSET
        else:
            mark = check_certificate_mark(_mark)

        _seal = d.pop("seal", UNSET)
        seal: CertificateSeal | Unset
        if isinstance(_seal, Unset):
            seal = UNSET
        else:
            seal = CertificateSeal.from_dict(_seal)

        certificate = cls(
            id=id,
            object_=object_,
            listing_id=listing_id,
            revision_id=revision_id,
            run_id=run_id,
            content_digest=content_digest,
            version_digest=version_digest,
            scopes=scopes,
            profile=profile,
            controls_catalogue=controls_catalogue,
            status=status,
            requested_at=requested_at,
            report_valid_until=report_valid_until,
            probation=probation,
            version=version,
            created_at=created_at,
            updated_at=updated_at,
            decided_at=decided_at,
            decision_reason_code=decision_reason_code,
            decision_reason=decision_reason,
            issued_at=issued_at,
            valid_until=valid_until,
            probation_until=probation_until,
            status_reason_code=status_reason_code,
            status_changed_at=status_changed_at,
            revoked_at=revoked_at,
            mark=mark,
            seal=seal,
        )

        return certificate
