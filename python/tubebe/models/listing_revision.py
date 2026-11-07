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

from ..models.revision_state import RevisionState, check_revision_state

if TYPE_CHECKING:
    from ..models.listing_content import ListingContent
    from ..models.revision_decision import RevisionDecision


T = TypeVar("T", bound="ListingRevision")


@_attrs_define
class ListingRevision:
    id: str
    object_: Literal["listing_revision"]
    listing_id: str
    number: int
    review_state: RevisionState
    material: bool | None
    """ Set at submit: a material change (scopes, data categories, hosting, digest or pricing basis against the last
    published revision) needs a second reviewer. """
    content: ListingContent
    """ The reviewable content of a revision. Optional while a draft; submitting needs slug, name, summary,
    description, countries_served, industries, pricing and support_url. Immutable from submit (content_digest). """
    content_digest: None | str
    submitted_at: datetime.datetime | None
    decision: None | RevisionDecision
    version: int
    created_at: datetime.datetime
    updated_at: datetime.datetime

    def to_dict(self) -> dict[str, Any]:
        from ..models.revision_decision import RevisionDecision

        id = self.id

        object_ = self.object_

        listing_id = self.listing_id

        number = self.number

        review_state: str = self.review_state

        material: bool | None
        material = self.material

        content = self.content.to_dict()

        content_digest: None | str
        content_digest = self.content_digest

        submitted_at: None | str
        if isinstance(self.submitted_at, datetime.datetime):
            submitted_at = self.submitted_at.isoformat()
        else:
            submitted_at = self.submitted_at

        decision: dict[str, Any] | None
        if isinstance(self.decision, RevisionDecision):
            decision = self.decision.to_dict()
        else:
            decision = self.decision

        version = self.version

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "object": object_,
                "listing_id": listing_id,
                "number": number,
                "review_state": review_state,
                "material": material,
                "content": content,
                "content_digest": content_digest,
                "submitted_at": submitted_at,
                "decision": decision,
                "version": version,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.listing_content import ListingContent
        from ..models.revision_decision import RevisionDecision

        d = dict(src_dict)
        id = d.pop("id")

        object_ = cast(Literal["listing_revision"], d.pop("object"))
        if object_ != "listing_revision":
            raise ValueError(
                f"object must match const 'listing_revision', got '{object_}'"
            )

        listing_id = d.pop("listing_id")

        number = d.pop("number")

        review_state = check_revision_state(d.pop("review_state"))

        def _parse_material(data: object) -> bool | None:
            if data is None:
                return data
            return cast(bool | None, data)

        material = _parse_material(d.pop("material"))

        content = ListingContent.from_dict(d.pop("content"))

        def _parse_content_digest(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        content_digest = _parse_content_digest(d.pop("content_digest"))

        def _parse_submitted_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                submitted_at_type_0 = datetime.datetime.fromisoformat(data)

                return submitted_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        submitted_at = _parse_submitted_at(d.pop("submitted_at"))

        def _parse_decision(data: object) -> None | RevisionDecision:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                decision_type_0 = RevisionDecision.from_dict(data)

                return decision_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | RevisionDecision, data)

        decision = _parse_decision(d.pop("decision"))

        version = d.pop("version")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        listing_revision = cls(
            id=id,
            object_=object_,
            listing_id=listing_id,
            number=number,
            review_state=review_state,
            material=material,
            content=content,
            content_digest=content_digest,
            submitted_at=submitted_at,
            decision=decision,
            version=version,
            created_at=created_at,
            updated_at=updated_at,
        )

        return listing_revision
