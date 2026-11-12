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

from ..models.project_brief_status import ProjectBriefStatus, check_project_brief_status
from ..models.project_brief_timeline import (
    ProjectBriefTimeline,
    check_project_brief_timeline,
)

if TYPE_CHECKING:
    from ..models.project_brief_consent import ProjectBriefConsent
    from ..models.project_brief_contact import ProjectBriefContact
    from ..models.project_brief_partner import ProjectBriefPartner


T = TypeVar("T", bound="ProjectBrief")


@_attrs_define
class ProjectBrief:
    """Your project brief. status: draft (nothing shared), sent (the partner can read it), accepted or declined (the
    partner's answer; a declined brief's content is erased from the partner's copy), withdrawn (your consent withdrawn,
    or a draft discarded: the partner reads nothing of it). consent.statement names the partner and exactly what it
    receives.

    """

    object_: Literal["project_brief"]
    id: str
    status: ProjectBriefStatus
    connector: str
    other_system: None | str
    sync_scope: str
    timeline: ProjectBriefTimeline
    contact: ProjectBriefContact
    """ The one person the partner may contact about this brief. """
    partner: ProjectBriefPartner
    consent: ProjectBriefConsent
    decided_at: datetime.datetime | None
    decline_reason: None | str
    created_by_member: str
    created_at: datetime.datetime
    updated_at: datetime.datetime

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_

        id = self.id

        status: str = self.status

        connector = self.connector

        other_system: None | str
        other_system = self.other_system

        sync_scope = self.sync_scope

        timeline: str = self.timeline

        contact = self.contact.to_dict()

        partner = self.partner.to_dict()

        consent = self.consent.to_dict()

        decided_at: None | str
        if isinstance(self.decided_at, datetime.datetime):
            decided_at = self.decided_at.isoformat()
        else:
            decided_at = self.decided_at

        decline_reason: None | str
        decline_reason = self.decline_reason

        created_by_member = self.created_by_member

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "object": object_,
                "id": id,
                "status": status,
                "connector": connector,
                "other_system": other_system,
                "sync_scope": sync_scope,
                "timeline": timeline,
                "contact": contact,
                "partner": partner,
                "consent": consent,
                "decided_at": decided_at,
                "decline_reason": decline_reason,
                "created_by_member": created_by_member,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.project_brief_consent import ProjectBriefConsent
        from ..models.project_brief_contact import ProjectBriefContact
        from ..models.project_brief_partner import ProjectBriefPartner

        d = dict(src_dict)
        object_ = cast(Literal["project_brief"], d.pop("object"))
        if object_ != "project_brief":
            raise ValueError(
                f"object must match const 'project_brief', got '{object_}'"
            )

        id = d.pop("id")

        status = check_project_brief_status(d.pop("status"))

        connector = d.pop("connector")

        def _parse_other_system(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        other_system = _parse_other_system(d.pop("other_system"))

        sync_scope = d.pop("sync_scope")

        timeline = check_project_brief_timeline(d.pop("timeline"))

        contact = ProjectBriefContact.from_dict(d.pop("contact"))

        partner = ProjectBriefPartner.from_dict(d.pop("partner"))

        consent = ProjectBriefConsent.from_dict(d.pop("consent"))

        def _parse_decided_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                decided_at_type_0 = datetime.datetime.fromisoformat(data)

                return decided_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        decided_at = _parse_decided_at(d.pop("decided_at"))

        def _parse_decline_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        decline_reason = _parse_decline_reason(d.pop("decline_reason"))

        created_by_member = d.pop("created_by_member")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        project_brief = cls(
            object_=object_,
            id=id,
            status=status,
            connector=connector,
            other_system=other_system,
            sync_scope=sync_scope,
            timeline=timeline,
            contact=contact,
            partner=partner,
            consent=consent,
            decided_at=decided_at,
            decline_reason=decline_reason,
            created_by_member=created_by_member,
            created_at=created_at,
            updated_at=updated_at,
        )

        return project_brief
