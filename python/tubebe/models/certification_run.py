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

from ..models.certification_profile import (
    CertificationProfile,
    check_certification_profile,
)
from ..models.certification_run_source import (
    CertificationRunSource,
    check_certification_run_source,
)
from ..models.certification_run_status import (
    CertificationRunStatus,
    check_certification_run_status,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.certification_run_readiness import CertificationRunReadiness
    from ..models.certification_run_thresholds import CertificationRunThresholds
    from ..models.control_result import ControlResult


T = TypeVar("T", bound="CertificationRun")


@_attrs_define
class CertificationRun:
    """A certification run of one listing revision, bound to its content digest, its solution version (version_digest) and
    its declared scopes (ADR-P4). Its results come from the certification harness (13.4) or are recorded by Tubebe;
    every control is pass or fail against DS-113's pilot thresholds, stored with the run, and the run passes only when
    every applicable control passes. readiness is advisory and never a certification. A passed run's report is valid for
    review for 14 days (DS-111; status expired after that).

    """

    id: str
    object_: Literal["partner_certification_run"]
    listing_id: str
    revision_id: str
    content_digest: str
    version_digest: str
    scopes: list[str]
    profile: list[CertificationProfile]
    publisher: bool
    """ CC-24 (supply chain) applies: a software listing. """
    regulated: bool
    """ CC-R1..CC-R6 apply: a payments, lending or insurance offering (DS-329). """
    controls_catalogue: str
    thresholds: CertificationRunThresholds
    """ DS-113's pilot values this run is judged by. """
    status: CertificationRunStatus
    evidence_file_ids: list[str]
    version: int
    created_at: datetime.datetime
    updated_at: datetime.datetime
    source: CertificationRunSource | Unset = UNSET
    harness_run_ref: str | Unset = UNSET
    completed_at: datetime.datetime | Unset = UNSET
    report_valid_until: datetime.datetime | Unset = UNSET
    results: list[ControlResult] | Unset = UNSET
    readiness: CertificationRunReadiness | Unset = UNSET
    """ Advisory only (ADR-P4 2.2); never stored on a listing, never public, never a threshold. """

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        object_ = self.object_

        listing_id = self.listing_id

        revision_id = self.revision_id

        content_digest = self.content_digest

        version_digest = self.version_digest

        scopes = self.scopes

        profile = []
        for profile_item_data in self.profile:
            profile_item: str = profile_item_data
            profile.append(profile_item)

        publisher = self.publisher

        regulated = self.regulated

        controls_catalogue = self.controls_catalogue

        thresholds = self.thresholds.to_dict()

        status: str = self.status

        evidence_file_ids = self.evidence_file_ids

        version = self.version

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        source: str | Unset = UNSET
        if not isinstance(self.source, Unset):
            source = self.source

        harness_run_ref = self.harness_run_ref

        completed_at: str | Unset = UNSET
        if not isinstance(self.completed_at, Unset):
            completed_at = self.completed_at.isoformat()

        report_valid_until: str | Unset = UNSET
        if not isinstance(self.report_valid_until, Unset):
            report_valid_until = self.report_valid_until.isoformat()

        results: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.results, Unset):
            results = []
            for results_item_data in self.results:
                results_item = results_item_data.to_dict()
                results.append(results_item)

        readiness: dict[str, Any] | Unset = UNSET
        if not isinstance(self.readiness, Unset):
            readiness = self.readiness.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "object": object_,
                "listing_id": listing_id,
                "revision_id": revision_id,
                "content_digest": content_digest,
                "version_digest": version_digest,
                "scopes": scopes,
                "profile": profile,
                "publisher": publisher,
                "regulated": regulated,
                "controls_catalogue": controls_catalogue,
                "thresholds": thresholds,
                "status": status,
                "evidence_file_ids": evidence_file_ids,
                "version": version,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )
        if source is not UNSET:
            field_dict["source"] = source
        if harness_run_ref is not UNSET:
            field_dict["harness_run_ref"] = harness_run_ref
        if completed_at is not UNSET:
            field_dict["completed_at"] = completed_at
        if report_valid_until is not UNSET:
            field_dict["report_valid_until"] = report_valid_until
        if results is not UNSET:
            field_dict["results"] = results
        if readiness is not UNSET:
            field_dict["readiness"] = readiness

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.certification_run_readiness import (
            CertificationRunReadiness,
        )
        from ..models.certification_run_thresholds import (
            CertificationRunThresholds,
        )
        from ..models.control_result import ControlResult

        d = dict(src_dict)
        id = d.pop("id")

        object_ = cast(Literal["partner_certification_run"], d.pop("object"))
        if object_ != "partner_certification_run":
            raise ValueError(
                f"object must match const 'partner_certification_run', got '{object_}'"
            )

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

        publisher = d.pop("publisher")

        regulated = d.pop("regulated")

        controls_catalogue = d.pop("controls_catalogue")

        thresholds = CertificationRunThresholds.from_dict(d.pop("thresholds"))

        status = check_certification_run_status(d.pop("status"))

        evidence_file_ids = cast(list[str], d.pop("evidence_file_ids"))

        version = d.pop("version")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        _source = d.pop("source", UNSET)
        source: CertificationRunSource | Unset
        if isinstance(_source, Unset):
            source = UNSET
        else:
            source = check_certification_run_source(_source)

        harness_run_ref = d.pop("harness_run_ref", UNSET)

        _completed_at = d.pop("completed_at", UNSET)
        completed_at: datetime.datetime | Unset
        if isinstance(_completed_at, Unset):
            completed_at = UNSET
        else:
            completed_at = datetime.datetime.fromisoformat(_completed_at)

        _report_valid_until = d.pop("report_valid_until", UNSET)
        report_valid_until: datetime.datetime | Unset
        if isinstance(_report_valid_until, Unset):
            report_valid_until = UNSET
        else:
            report_valid_until = datetime.datetime.fromisoformat(_report_valid_until)

        _results = d.pop("results", UNSET)
        results: list[ControlResult] | Unset = UNSET
        if _results is not UNSET:
            results = []
            for results_item_data in _results:
                results_item = ControlResult.from_dict(results_item_data)

                results.append(results_item)

        _readiness = d.pop("readiness", UNSET)
        readiness: CertificationRunReadiness | Unset
        if isinstance(_readiness, Unset):
            readiness = UNSET
        else:
            readiness = CertificationRunReadiness.from_dict(_readiness)

        certification_run = cls(
            id=id,
            object_=object_,
            listing_id=listing_id,
            revision_id=revision_id,
            content_digest=content_digest,
            version_digest=version_digest,
            scopes=scopes,
            profile=profile,
            publisher=publisher,
            regulated=regulated,
            controls_catalogue=controls_catalogue,
            thresholds=thresholds,
            status=status,
            evidence_file_ids=evidence_file_ids,
            version=version,
            created_at=created_at,
            updated_at=updated_at,
            source=source,
            harness_run_ref=harness_run_ref,
            completed_at=completed_at,
            report_valid_until=report_valid_until,
            results=results,
            readiness=readiness,
        )

        return certification_run
