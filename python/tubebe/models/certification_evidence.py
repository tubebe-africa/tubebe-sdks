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
from typing_extensions import Self

from ..models.certification_evidence_content_type import (
    CertificationEvidenceContentType,
    check_certification_evidence_content_type,
)
from ..models.certification_evidence_scan_status import (
    CertificationEvidenceScanStatus,
    check_certification_evidence_scan_status,
)
from ..models.evidence_kind import EvidenceKind, check_evidence_kind

T = TypeVar("T", bound="CertificationEvidence")


@_attrs_define
class CertificationEvidence:
    """A certification evidence file (ADR-P7): quarantined until a malware scan, then clean (readable by you and Tubebe's
    certification reviewers only, never public), rejected (scan_finding names what was found; the content is destroyed)
    or scan_failed (no verdict after three attempts; upload it again). sha256 is computed by the server over the bytes
    uploaded.

    """

    id: str
    object_: Literal["certification_evidence"]
    kind: EvidenceKind
    content_type: CertificationEvidenceContentType
    size_bytes: int
    sha256: str
    scan_status: CertificationEvidenceScanStatus
    scan_finding: None | str
    """ What the scanner found (rejected) or why there was no verdict (scan_failed). """
    scanned_at: datetime.datetime | None
    retain_until: datetime.datetime
    """ Uncited evidence is kept for a period counsel sets (a placeholder of 24 months until then). """
    erased: bool
    """ The content is destroyed (a refused file, or past retention); the record stays. """
    created_at: datetime.datetime

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        object_ = self.object_

        kind: str = self.kind

        content_type: str = self.content_type

        size_bytes = self.size_bytes

        sha256 = self.sha256

        scan_status: str = self.scan_status

        scan_finding: None | str
        scan_finding = self.scan_finding

        scanned_at: None | str
        if isinstance(self.scanned_at, datetime.datetime):
            scanned_at = self.scanned_at.isoformat()
        else:
            scanned_at = self.scanned_at

        retain_until = self.retain_until.isoformat()

        erased = self.erased

        created_at = self.created_at.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "object": object_,
                "kind": kind,
                "content_type": content_type,
                "size_bytes": size_bytes,
                "sha256": sha256,
                "scan_status": scan_status,
                "scan_finding": scan_finding,
                "scanned_at": scanned_at,
                "retain_until": retain_until,
                "erased": erased,
                "created_at": created_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        object_ = cast(Literal["certification_evidence"], d.pop("object"))
        if object_ != "certification_evidence":
            raise ValueError(
                f"object must match const 'certification_evidence', got '{object_}'"
            )

        kind = check_evidence_kind(d.pop("kind"))

        content_type = check_certification_evidence_content_type(d.pop("content_type"))

        size_bytes = d.pop("size_bytes")

        sha256 = d.pop("sha256")

        scan_status = check_certification_evidence_scan_status(d.pop("scan_status"))

        def _parse_scan_finding(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        scan_finding = _parse_scan_finding(d.pop("scan_finding"))

        def _parse_scanned_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                scanned_at_type_0 = datetime.datetime.fromisoformat(data)

                return scanned_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        scanned_at = _parse_scanned_at(d.pop("scanned_at"))

        retain_until = datetime.datetime.fromisoformat(d.pop("retain_until"))

        erased = d.pop("erased")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        certification_evidence = cls(
            id=id,
            object_=object_,
            kind=kind,
            content_type=content_type,
            size_bytes=size_bytes,
            sha256=sha256,
            scan_status=scan_status,
            scan_finding=scan_finding,
            scanned_at=scanned_at,
            retain_until=retain_until,
            erased=erased,
            created_at=created_at,
        )

        return certification_evidence
