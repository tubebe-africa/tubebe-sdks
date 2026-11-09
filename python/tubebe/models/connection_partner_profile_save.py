# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

if TYPE_CHECKING:
    from ..models.connection_partner_profile_content import (
        ConnectionPartnerProfileContent,
    )


T = TypeVar("T", bound="ConnectionPartnerProfileSave")


@_attrs_define
class ConnectionPartnerProfileSave:
    note: str
    profile: ConnectionPartnerProfileContent
    """ What one trading relationship needs beyond the mapping template, so the template stays the same for every
    partner: code-list overrides, the partner's own numbers for parties, locations and products, unit and reason
    codes, header code variants, splitting, formats and control-number sequences. The connector applies it; Tubebe
    never resolves a party, location or product through the partner's numbers. """

    def to_dict(self) -> dict[str, Any]:
        note = self.note

        profile = self.profile.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "note": note,
                "profile": profile,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.connection_partner_profile_content import (
            ConnectionPartnerProfileContent,
        )

        d = dict(src_dict)
        note = d.pop("note")

        profile = ConnectionPartnerProfileContent.from_dict(d.pop("profile"))

        connection_partner_profile_save = cls(
            note=note,
            profile=profile,
        )

        return connection_partner_profile_save
