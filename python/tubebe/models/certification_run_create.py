# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.certification_profile import (
    CertificationProfile,
    check_certification_profile,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="CertificationRunCreate")


@_attrs_define
class CertificationRunCreate:
    listing_id: str
    revision_id: str
    """ A revision whose content is frozen (submitted, in screening or approved), with its version_digest declared.
    """
    profile: list[CertificationProfile]
    """ The roles you certify (AC-4.2). """
    evidence_file_ids: list[str] | Unset = UNSET
    """ Clean certification evidence of your organisation; at most 200 MiB in all. """

    def to_dict(self) -> dict[str, Any]:
        listing_id = self.listing_id

        revision_id = self.revision_id

        profile = []
        for profile_item_data in self.profile:
            profile_item: str = profile_item_data
            profile.append(profile_item)

        evidence_file_ids: list[str] | Unset = UNSET
        if not isinstance(self.evidence_file_ids, Unset):
            evidence_file_ids = self.evidence_file_ids

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "listing_id": listing_id,
                "revision_id": revision_id,
                "profile": profile,
            }
        )
        if evidence_file_ids is not UNSET:
            field_dict["evidence_file_ids"] = evidence_file_ids

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        listing_id = d.pop("listing_id")

        revision_id = d.pop("revision_id")

        profile = []
        _profile = d.pop("profile")
        for profile_item_data in _profile:
            profile_item = check_certification_profile(profile_item_data)

            profile.append(profile_item)

        evidence_file_ids = cast(list[str], d.pop("evidence_file_ids", UNSET))

        certification_run_create = cls(
            listing_id=listing_id,
            revision_id=revision_id,
            profile=profile,
            evidence_file_ids=evidence_file_ids,
        )

        return certification_run_create
