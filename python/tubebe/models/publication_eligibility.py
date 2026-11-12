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

from ..types import UNSET, Unset

T = TypeVar("T", bound="PublicationEligibility")


@_attrs_define
class PublicationEligibility:
    """The publication eligibility predicate for one of your listings (directory-eligibility@4): eligible only when every
    condition holds; otherwise blockers names each one that does not (flag_off, not_published, revision_not_approved,
    editorial_policy_superseded, profile_not_active, kyb_not_current, publisher_not_verified, no_valid_certificate,
    claims_exceed_certificate, suspended, category_not_permitted, licence_not_verified (a regulated offering until
    Tubebe has recorded a current licence check for the activity it shows), jurisdiction_not_admitted,
    probation_not_passed (a connector or SaaS app listing until the certificate it shows has passed Tubebe's review at
    the end of its 30-day probation), certification_state_stale (Tubebe's certification status could not be confirmed in
    the last 15 minutes; it clears without any action of yours), predicate_error; clients tolerate new values).

    """

    object_: Literal["publication_eligibility"]
    listing_id: str
    eligible: bool
    blockers: list[str]
    predicate_version: str
    revision_id: str | Unset = UNSET
    certificate_id: str | Unset = UNSET
    since: datetime.datetime | Unset = UNSET
    """ When the listing became publicly eligible (its open publication). """

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_

        listing_id = self.listing_id

        eligible = self.eligible

        blockers = self.blockers

        predicate_version = self.predicate_version

        revision_id = self.revision_id

        certificate_id = self.certificate_id

        since: str | Unset = UNSET
        if not isinstance(self.since, Unset):
            since = self.since.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "object": object_,
                "listing_id": listing_id,
                "eligible": eligible,
                "blockers": blockers,
                "predicate_version": predicate_version,
            }
        )
        if revision_id is not UNSET:
            field_dict["revision_id"] = revision_id
        if certificate_id is not UNSET:
            field_dict["certificate_id"] = certificate_id
        if since is not UNSET:
            field_dict["since"] = since

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        object_ = cast(Literal["publication_eligibility"], d.pop("object"))
        if object_ != "publication_eligibility":
            raise ValueError(
                f"object must match const 'publication_eligibility', got '{object_}'"
            )

        listing_id = d.pop("listing_id")

        eligible = d.pop("eligible")

        blockers = cast(list[str], d.pop("blockers"))

        predicate_version = d.pop("predicate_version")

        revision_id = d.pop("revision_id", UNSET)

        certificate_id = d.pop("certificate_id", UNSET)

        _since = d.pop("since", UNSET)
        since: datetime.datetime | Unset
        if isinstance(_since, Unset):
            since = UNSET
        else:
            since = datetime.datetime.fromisoformat(_since)

        publication_eligibility = cls(
            object_=object_,
            listing_id=listing_id,
            eligible=eligible,
            blockers=blockers,
            predicate_version=predicate_version,
            revision_id=revision_id,
            certificate_id=certificate_id,
            since=since,
        )

        return publication_eligibility
