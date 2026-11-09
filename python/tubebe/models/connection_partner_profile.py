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
from attrs import field as _attrs_field
from typing_extensions import Self

if TYPE_CHECKING:
    from ..models.connection_partner_profile_content import (
        ConnectionPartnerProfileContent,
    )


T = TypeVar("T", bound="ConnectionPartnerProfile")


@_attrs_define
class ConnectionPartnerProfile:
    """A version of a connection's partner profile. Versions are kept, never changed or deleted. Before the first save the
    profile is version 0, empty, with no note, author or time.

    """

    object_: Literal["partner_profile"]
    connection_id: str
    version: int
    profile: ConnectionPartnerProfileContent
    """ What one trading relationship needs beyond the mapping template, so the template stays the same for every
    partner: code-list overrides, the partner's own numbers for parties, locations and products, unit and reason
    codes, header code variants, splitting, formats and control-number sequences. The connector applies it; Tubebe
    never resolves a party, location or product through the partner's numbers. """
    note: None | str
    """ Why this version was saved. """
    created_by: None | str
    """ Who saved it: a membership ID, or the client of a connector. """
    created_at: datetime.datetime | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_

        connection_id = self.connection_id

        version = self.version

        profile = self.profile.to_dict()

        note: None | str
        note = self.note

        created_by: None | str
        created_by = self.created_by

        created_at: None | str
        if isinstance(self.created_at, datetime.datetime):
            created_at = self.created_at.isoformat()
        else:
            created_at = self.created_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "connection_id": connection_id,
                "version": version,
                "profile": profile,
                "note": note,
                "created_by": created_by,
                "created_at": created_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.connection_partner_profile_content import (
            ConnectionPartnerProfileContent,
        )

        d = dict(src_dict)
        object_ = cast(Literal["partner_profile"], d.pop("object"))
        if object_ != "partner_profile":
            raise ValueError(
                f"object must match const 'partner_profile', got '{object_}'"
            )

        connection_id = d.pop("connection_id")

        version = d.pop("version")

        profile = ConnectionPartnerProfileContent.from_dict(d.pop("profile"))

        def _parse_note(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        note = _parse_note(d.pop("note"))

        def _parse_created_by(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        created_by = _parse_created_by(d.pop("created_by"))

        def _parse_created_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                created_at_type_0 = datetime.datetime.fromisoformat(data)

                return created_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        created_at = _parse_created_at(d.pop("created_at"))

        connection_partner_profile = cls(
            object_=object_,
            connection_id=connection_id,
            version=version,
            profile=profile,
            note=note,
            created_by=created_by,
            created_at=created_at,
        )

        connection_partner_profile.additional_properties = d
        return connection_partner_profile

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
