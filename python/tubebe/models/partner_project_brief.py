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

from ..models.partner_project_brief_shared_fields_item import (
    PartnerProjectBriefSharedFieldsItem,
    check_partner_project_brief_shared_fields_item,
)
from ..models.partner_project_brief_status import (
    PartnerProjectBriefStatus,
    check_partner_project_brief_status,
)
from ..models.partner_project_brief_timeline_type_1 import (
    PartnerProjectBriefTimelineType1,
    check_partner_project_brief_timeline_type_1,
)
from ..models.partner_project_brief_timeline_type_2_type_1 import (
    PartnerProjectBriefTimelineType2Type1,
    check_partner_project_brief_timeline_type_2_type_1,
)
from ..models.partner_project_brief_timeline_type_3_type_1 import (
    PartnerProjectBriefTimelineType3Type1,
    check_partner_project_brief_timeline_type_3_type_1,
)

if TYPE_CHECKING:
    from ..models.partner_project_brief_listing import PartnerProjectBriefListing
    from ..models.project_brief_contact import ProjectBriefContact


T = TypeVar("T", bound="PartnerProjectBrief")


@_attrs_define
class PartnerProjectBrief:
    """A project brief a customer sent you, holding only what its consent names (shared_fields). status: sent (waiting for
    your answer), accepted, declined (the content is no longer shown to you). A brief whose consent the customer
    withdrew is not returned at all.

    """

    object_: Literal["partner_project_brief"]
    id: str
    status: PartnerProjectBriefStatus
    listing: PartnerProjectBriefListing
    shared_fields: list[PartnerProjectBriefSharedFieldsItem]
    organisation_name: None | str
    connector: None | str
    other_system: None | str
    sync_scope: None | str
    timeline: (
        None
        | PartnerProjectBriefTimelineType1
        | PartnerProjectBriefTimelineType2Type1
        | PartnerProjectBriefTimelineType3Type1
    )
    contact: None | ProjectBriefContact
    sent_at: datetime.datetime
    decided_at: datetime.datetime | None
    decline_reason: None | str

    def to_dict(self) -> dict[str, Any]:
        from ..models.project_brief_contact import ProjectBriefContact

        object_ = self.object_

        id = self.id

        status: str = self.status

        listing = self.listing.to_dict()

        shared_fields = []
        for shared_fields_item_data in self.shared_fields:
            shared_fields_item: str = shared_fields_item_data
            shared_fields.append(shared_fields_item)

        organisation_name: None | str
        organisation_name = self.organisation_name

        connector: None | str
        connector = self.connector

        other_system: None | str
        other_system = self.other_system

        sync_scope: None | str
        sync_scope = self.sync_scope

        timeline: None | str
        if (
            isinstance(self.timeline, str)
            or isinstance(self.timeline, str)
            or isinstance(self.timeline, str)
        ):
            timeline = self.timeline
        else:
            timeline = self.timeline

        contact: dict[str, Any] | None
        if isinstance(self.contact, ProjectBriefContact):
            contact = self.contact.to_dict()
        else:
            contact = self.contact

        sent_at = self.sent_at.isoformat()

        decided_at: None | str
        if isinstance(self.decided_at, datetime.datetime):
            decided_at = self.decided_at.isoformat()
        else:
            decided_at = self.decided_at

        decline_reason: None | str
        decline_reason = self.decline_reason

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "object": object_,
                "id": id,
                "status": status,
                "listing": listing,
                "shared_fields": shared_fields,
                "organisation_name": organisation_name,
                "connector": connector,
                "other_system": other_system,
                "sync_scope": sync_scope,
                "timeline": timeline,
                "contact": contact,
                "sent_at": sent_at,
                "decided_at": decided_at,
                "decline_reason": decline_reason,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.partner_project_brief_listing import (
            PartnerProjectBriefListing,
        )
        from ..models.project_brief_contact import ProjectBriefContact

        d = dict(src_dict)
        object_ = cast(Literal["partner_project_brief"], d.pop("object"))
        if object_ != "partner_project_brief":
            raise ValueError(
                f"object must match const 'partner_project_brief', got '{object_}'"
            )

        id = d.pop("id")

        status = check_partner_project_brief_status(d.pop("status"))

        listing = PartnerProjectBriefListing.from_dict(d.pop("listing"))

        shared_fields = []
        _shared_fields = d.pop("shared_fields")
        for shared_fields_item_data in _shared_fields:
            shared_fields_item = check_partner_project_brief_shared_fields_item(
                shared_fields_item_data
            )

            shared_fields.append(shared_fields_item)

        def _parse_organisation_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        organisation_name = _parse_organisation_name(d.pop("organisation_name"))

        def _parse_connector(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        connector = _parse_connector(d.pop("connector"))

        def _parse_other_system(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        other_system = _parse_other_system(d.pop("other_system"))

        def _parse_sync_scope(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        sync_scope = _parse_sync_scope(d.pop("sync_scope"))

        def _parse_timeline(
            data: object,
        ) -> (
            None
            | PartnerProjectBriefTimelineType1
            | PartnerProjectBriefTimelineType2Type1
            | PartnerProjectBriefTimelineType3Type1
        ):
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                timeline_type_1 = check_partner_project_brief_timeline_type_1(data)

                return timeline_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                timeline_type_2_type_1 = (
                    check_partner_project_brief_timeline_type_2_type_1(data)
                )

                return timeline_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                timeline_type_3_type_1 = (
                    check_partner_project_brief_timeline_type_3_type_1(data)
                )

                return timeline_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                None
                | PartnerProjectBriefTimelineType1
                | PartnerProjectBriefTimelineType2Type1
                | PartnerProjectBriefTimelineType3Type1,
                data,
            )

        timeline = _parse_timeline(d.pop("timeline"))

        def _parse_contact(data: object) -> None | ProjectBriefContact:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                contact_type_0 = ProjectBriefContact.from_dict(data)

                return contact_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ProjectBriefContact, data)

        contact = _parse_contact(d.pop("contact"))

        sent_at = datetime.datetime.fromisoformat(d.pop("sent_at"))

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

        partner_project_brief = cls(
            object_=object_,
            id=id,
            status=status,
            listing=listing,
            shared_fields=shared_fields,
            organisation_name=organisation_name,
            connector=connector,
            other_system=other_system,
            sync_scope=sync_scope,
            timeline=timeline,
            contact=contact,
            sent_at=sent_at,
            decided_at=decided_at,
            decline_reason=decline_reason,
        )

        return partner_project_brief
