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

from ..models.listing_event_actor_type import (
    ListingEventActorType,
    check_listing_event_actor_type,
)
from ..models.listing_event_kind import ListingEventKind, check_listing_event_kind

T = TypeVar("T", bound="ListingEvent")


@_attrs_define
class ListingEvent:
    """One transition of the listing's history. Tubebe staff are shown as actor_type staff, never by name."""

    id: str
    object_: Literal["listing_event"]
    revision_id: None | str
    kind: ListingEventKind
    from_state: None | str
    to_state: str
    actor_type: ListingEventActorType
    reason_code: None | str
    reason: None | str
    policy_version: None | str
    at: datetime.datetime

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        object_ = self.object_

        revision_id: None | str
        revision_id = self.revision_id

        kind: str = self.kind

        from_state: None | str
        from_state = self.from_state

        to_state = self.to_state

        actor_type: str = self.actor_type

        reason_code: None | str
        reason_code = self.reason_code

        reason: None | str
        reason = self.reason

        policy_version: None | str
        policy_version = self.policy_version

        at = self.at.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "object": object_,
                "revision_id": revision_id,
                "kind": kind,
                "from_state": from_state,
                "to_state": to_state,
                "actor_type": actor_type,
                "reason_code": reason_code,
                "reason": reason,
                "policy_version": policy_version,
                "at": at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        object_ = cast(Literal["listing_event"], d.pop("object"))
        if object_ != "listing_event":
            raise ValueError(
                f"object must match const 'listing_event', got '{object_}'"
            )

        def _parse_revision_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        revision_id = _parse_revision_id(d.pop("revision_id"))

        kind = check_listing_event_kind(d.pop("kind"))

        def _parse_from_state(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        from_state = _parse_from_state(d.pop("from_state"))

        to_state = d.pop("to_state")

        actor_type = check_listing_event_actor_type(d.pop("actor_type"))

        def _parse_reason_code(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        reason_code = _parse_reason_code(d.pop("reason_code"))

        def _parse_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        reason = _parse_reason(d.pop("reason"))

        def _parse_policy_version(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        policy_version = _parse_policy_version(d.pop("policy_version"))

        at = datetime.datetime.fromisoformat(d.pop("at"))

        listing_event = cls(
            id=id,
            object_=object_,
            revision_id=revision_id,
            kind=kind,
            from_state=from_state,
            to_state=to_state,
            actor_type=actor_type,
            reason_code=reason_code,
            reason=reason,
            policy_version=policy_version,
            at=at,
        )

        return listing_event
