# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.project_brief_consent_shares_item import (
    ProjectBriefConsentSharesItem,
    check_project_brief_consent_shares_item,
)

T = TypeVar("T", bound="ProjectBriefConsent")


@_attrs_define
class ProjectBriefConsent:
    statement: None | str
    """ The consent statement: the one shown before sending, then the one agreed to. """
    sha256: None | str
    shares: list[ProjectBriefConsentSharesItem]
    given_at: datetime.datetime | None
    given_by_member: None | str
    withdrawn_at: datetime.datetime | None
    withdrawn_by_member: None | str
    partner_has_access: bool

    def to_dict(self) -> dict[str, Any]:
        statement: None | str
        statement = self.statement

        sha256: None | str
        sha256 = self.sha256

        shares = []
        for shares_item_data in self.shares:
            shares_item: str = shares_item_data
            shares.append(shares_item)

        given_at: None | str
        if isinstance(self.given_at, datetime.datetime):
            given_at = self.given_at.isoformat()
        else:
            given_at = self.given_at

        given_by_member: None | str
        given_by_member = self.given_by_member

        withdrawn_at: None | str
        if isinstance(self.withdrawn_at, datetime.datetime):
            withdrawn_at = self.withdrawn_at.isoformat()
        else:
            withdrawn_at = self.withdrawn_at

        withdrawn_by_member: None | str
        withdrawn_by_member = self.withdrawn_by_member

        partner_has_access = self.partner_has_access

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "statement": statement,
                "sha256": sha256,
                "shares": shares,
                "given_at": given_at,
                "given_by_member": given_by_member,
                "withdrawn_at": withdrawn_at,
                "withdrawn_by_member": withdrawn_by_member,
                "partner_has_access": partner_has_access,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)

        def _parse_statement(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        statement = _parse_statement(d.pop("statement"))

        def _parse_sha256(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        sha256 = _parse_sha256(d.pop("sha256"))

        shares = []
        _shares = d.pop("shares")
        for shares_item_data in _shares:
            shares_item = check_project_brief_consent_shares_item(shares_item_data)

            shares.append(shares_item)

        def _parse_given_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                given_at_type_0 = datetime.datetime.fromisoformat(data)

                return given_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        given_at = _parse_given_at(d.pop("given_at"))

        def _parse_given_by_member(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        given_by_member = _parse_given_by_member(d.pop("given_by_member"))

        def _parse_withdrawn_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                withdrawn_at_type_0 = datetime.datetime.fromisoformat(data)

                return withdrawn_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        withdrawn_at = _parse_withdrawn_at(d.pop("withdrawn_at"))

        def _parse_withdrawn_by_member(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        withdrawn_by_member = _parse_withdrawn_by_member(d.pop("withdrawn_by_member"))

        partner_has_access = d.pop("partner_has_access")

        project_brief_consent = cls(
            statement=statement,
            sha256=sha256,
            shares=shares,
            given_at=given_at,
            given_by_member=given_by_member,
            withdrawn_at=withdrawn_at,
            withdrawn_by_member=withdrawn_by_member,
            partner_has_access=partner_has_access,
        )

        return project_brief_consent
