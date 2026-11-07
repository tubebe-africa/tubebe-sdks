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

from ..models.access_event_operation import (
    AccessEventOperation,
    check_access_event_operation,
)

if TYPE_CHECKING:
    from ..models.named_party import NamedParty


T = TypeVar("T", bound="AccessEvent")


@_attrs_define
class AccessEvent:
    """One read of your shared data by a recipient ("who accessed my data", NR-7.6): the organisation, the reader's roles
    and a pseudonymous reference to the person (stable per recipient; CA-9), never their name.

    """

    id: str
    object_: Literal["access_event"]
    at: datetime.datetime
    grant_id: str
    grantee: NamedParty
    """ An organisation by its registered business name. """
    actor_reference: str
    actor_roles: list[str]
    operation: AccessEventOperation
    resource_ids: list[str]

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        object_ = self.object_

        at = self.at.isoformat()

        grant_id = self.grant_id

        grantee = self.grantee.to_dict()

        actor_reference = self.actor_reference

        actor_roles = self.actor_roles

        operation: str = self.operation

        resource_ids = self.resource_ids

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "object": object_,
                "at": at,
                "grant_id": grant_id,
                "grantee": grantee,
                "actor_reference": actor_reference,
                "actor_roles": actor_roles,
                "operation": operation,
                "resource_ids": resource_ids,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.named_party import NamedParty

        d = dict(src_dict)
        id = d.pop("id")

        object_ = cast(Literal["access_event"], d.pop("object"))
        if object_ != "access_event":
            raise ValueError(f"object must match const 'access_event', got '{object_}'")

        at = datetime.datetime.fromisoformat(d.pop("at"))

        grant_id = d.pop("grant_id")

        grantee = NamedParty.from_dict(d.pop("grantee"))

        actor_reference = d.pop("actor_reference")

        actor_roles = cast(list[str], d.pop("actor_roles"))

        operation = check_access_event_operation(d.pop("operation"))

        resource_ids = cast(list[str], d.pop("resource_ids"))

        access_event = cls(
            id=id,
            object_=object_,
            at=at,
            grant_id=grant_id,
            grantee=grantee,
            actor_reference=actor_reference,
            actor_roles=actor_roles,
            operation=operation,
            resource_ids=resource_ids,
        )

        return access_event
