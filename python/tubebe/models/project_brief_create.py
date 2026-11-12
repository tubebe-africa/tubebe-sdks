# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.project_brief_create_timeline import (
    ProjectBriefCreateTimeline,
    check_project_brief_create_timeline,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.project_brief_contact import ProjectBriefContact


T = TypeVar("T", bound="ProjectBriefCreate")


@_attrs_define
class ProjectBriefCreate:
    connector: str
    """ A catalogued connector (GET /connectors), or "other". """
    sync_scope: str
    """ What you want synced, in your own words. """
    timeline: ProjectBriefCreateTimeline
    contact: ProjectBriefContact
    """ The one person the partner may contact about this brief. """
    listing_id: str
    """ An implementation_service listing the Partner Directory shows (GET
    /directory/listings?type=implementation_service). """
    other_system: str | Unset = UNSET
    """ The system, when connector is "other" (and only then). """

    def to_dict(self) -> dict[str, Any]:
        connector = self.connector

        sync_scope = self.sync_scope

        timeline: str = self.timeline

        contact = self.contact.to_dict()

        listing_id = self.listing_id

        other_system = self.other_system

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "connector": connector,
                "sync_scope": sync_scope,
                "timeline": timeline,
                "contact": contact,
                "listing_id": listing_id,
            }
        )
        if other_system is not UNSET:
            field_dict["other_system"] = other_system

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.project_brief_contact import ProjectBriefContact

        d = dict(src_dict)
        connector = d.pop("connector")

        sync_scope = d.pop("sync_scope")

        timeline = check_project_brief_create_timeline(d.pop("timeline"))

        contact = ProjectBriefContact.from_dict(d.pop("contact"))

        listing_id = d.pop("listing_id")

        other_system = d.pop("other_system", UNSET)

        project_brief_create = cls(
            connector=connector,
            sync_scope=sync_scope,
            timeline=timeline,
            contact=contact,
            listing_id=listing_id,
            other_system=other_system,
        )

        return project_brief_create
