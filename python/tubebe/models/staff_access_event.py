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

from ..models.staff_access_event_data_class import (
    StaffAccessEventDataClass,
    check_staff_access_event_data_class,
)
from ..models.staff_access_event_staff_roles_item import (
    StaffAccessEventStaffRolesItem,
    check_staff_access_event_staff_roles_item,
)
from ..models.staff_access_event_subject import (
    StaffAccessEventSubject,
    check_staff_access_event_subject,
)

T = TypeVar("T", bound="StaffAccessEvent")


@_attrs_define
class StaffAccessEvent:
    """One reveal of your organisation's data by Tubebe staff in Tubebe's operations console (journey gap F63): the
    operator's role (never who), the record it concerned, the data class and the names of the fields revealed (never
    their values), and the reason and ticket the operator gave, when given.

    """

    id: str
    object_: Literal["staff_access_event"]
    at: datetime.datetime
    subject: StaffAccessEventSubject
    """ Your request to join the network, its request for information, your partner application, or a claim of it.
    """
    staff_roles: list[StaffAccessEventStaffRolesItem]
    data_class: StaffAccessEventDataClass
    revealed_fields: list[str]
    reason: None | str
    ticket: None | str

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        object_ = self.object_

        at = self.at.isoformat()

        subject: str = self.subject

        staff_roles = []
        for staff_roles_item_data in self.staff_roles:
            staff_roles_item: str = staff_roles_item_data
            staff_roles.append(staff_roles_item)

        data_class: str = self.data_class

        revealed_fields = self.revealed_fields

        reason: None | str
        reason = self.reason

        ticket: None | str
        ticket = self.ticket

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "object": object_,
                "at": at,
                "subject": subject,
                "staff_roles": staff_roles,
                "data_class": data_class,
                "revealed_fields": revealed_fields,
                "reason": reason,
                "ticket": ticket,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        object_ = cast(Literal["staff_access_event"], d.pop("object"))
        if object_ != "staff_access_event":
            raise ValueError(
                f"object must match const 'staff_access_event', got '{object_}'"
            )

        at = datetime.datetime.fromisoformat(d.pop("at"))

        subject = check_staff_access_event_subject(d.pop("subject"))

        staff_roles = []
        _staff_roles = d.pop("staff_roles")
        for staff_roles_item_data in _staff_roles:
            staff_roles_item = check_staff_access_event_staff_roles_item(
                staff_roles_item_data
            )

            staff_roles.append(staff_roles_item)

        data_class = check_staff_access_event_data_class(d.pop("data_class"))

        revealed_fields = cast(list[str], d.pop("revealed_fields"))

        def _parse_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        reason = _parse_reason(d.pop("reason"))

        def _parse_ticket(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        ticket = _parse_ticket(d.pop("ticket"))

        staff_access_event = cls(
            id=id,
            object_=object_,
            at=at,
            subject=subject,
            staff_roles=staff_roles,
            data_class=data_class,
            revealed_fields=revealed_fields,
            reason=reason,
            ticket=ticket,
        )

        return staff_access_event
