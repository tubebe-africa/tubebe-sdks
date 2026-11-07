# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.package import Package, check_package
from ..models.purpose import Purpose, check_purpose

if TYPE_CHECKING:
    from ..models.directory_party import DirectoryParty


T = TypeVar("T", bound="SharedUnder")


@_attrs_define
class SharedUnder:
    """The grant a shared answer is given under."""

    grant_id: str
    grantor: DirectoryParty
    """ An organisation as a shared view shows it: registered business name and Trade Address only (directory data).
    A sole trader's name is withheld (name_withheld true). """
    purpose: Purpose
    scopes: list[Package]
    expires_at: datetime.datetime

    def to_dict(self) -> dict[str, Any]:
        grant_id = self.grant_id

        grantor = self.grantor.to_dict()

        purpose: str = self.purpose

        scopes = []
        for scopes_item_data in self.scopes:
            scopes_item: str = scopes_item_data
            scopes.append(scopes_item)

        expires_at = self.expires_at.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "grant_id": grant_id,
                "grantor": grantor,
                "purpose": purpose,
                "scopes": scopes,
                "expires_at": expires_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.directory_party import DirectoryParty

        d = dict(src_dict)
        grant_id = d.pop("grant_id")

        grantor = DirectoryParty.from_dict(d.pop("grantor"))

        purpose = check_purpose(d.pop("purpose"))

        scopes = []
        _scopes = d.pop("scopes")
        for scopes_item_data in _scopes:
            scopes_item = check_package(scopes_item_data)

            scopes.append(scopes_item)

        expires_at = datetime.datetime.fromisoformat(d.pop("expires_at"))

        shared_under = cls(
            grant_id=grant_id,
            grantor=grantor,
            purpose=purpose,
            scopes=scopes,
            expires_at=expires_at,
        )

        return shared_under
