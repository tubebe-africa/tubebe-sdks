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

from ..models.package import Package, check_package
from ..models.purpose import Purpose, check_purpose
from ..models.shared_grant_coverage import (
    SharedGrantCoverage,
    check_shared_grant_coverage,
)
from ..models.shared_grant_status import SharedGrantStatus, check_shared_grant_status

if TYPE_CHECKING:
    from ..models.directory_party import DirectoryParty


T = TypeVar("T", bound="SharedGrant")


@_attrs_define
class SharedGrant:
    """A grant your organisation received (any state; a withdrawn one shares nothing)."""

    id: str
    object_: Literal["shared_grant"]
    grantor: DirectoryParty
    """ An organisation as a shared view shows it: registered business name and Trade Address only (directory data).
    A sole trader's name is withheld (name_withheld true). """
    purpose: Purpose
    coverage: SharedGrantCoverage
    scopes: list[Package]
    period_from: datetime.datetime | None
    period_to: datetime.datetime | None
    include_future: bool
    counterparty: DirectoryParty | None
    """ coverage counterparty: the organisation whose trades with the grantor are shared (migration 0088); null
    otherwise. """
    trade_count: int | None
    status: SharedGrantStatus
    granted_at: datetime.datetime
    expires_at: datetime.datetime
    revoked_at: datetime.datetime | None
    summary_en: str
    summary_sw: str

    def to_dict(self) -> dict[str, Any]:
        from ..models.directory_party import DirectoryParty

        id = self.id

        object_ = self.object_

        grantor = self.grantor.to_dict()

        purpose: str = self.purpose

        coverage: str = self.coverage

        scopes = []
        for scopes_item_data in self.scopes:
            scopes_item: str = scopes_item_data
            scopes.append(scopes_item)

        period_from: None | str
        if isinstance(self.period_from, datetime.datetime):
            period_from = self.period_from.isoformat()
        else:
            period_from = self.period_from

        period_to: None | str
        if isinstance(self.period_to, datetime.datetime):
            period_to = self.period_to.isoformat()
        else:
            period_to = self.period_to

        include_future = self.include_future

        counterparty: dict[str, Any] | None
        if isinstance(self.counterparty, DirectoryParty):
            counterparty = self.counterparty.to_dict()
        else:
            counterparty = self.counterparty

        trade_count: int | None
        trade_count = self.trade_count

        status: str = self.status

        granted_at = self.granted_at.isoformat()

        expires_at = self.expires_at.isoformat()

        revoked_at: None | str
        if isinstance(self.revoked_at, datetime.datetime):
            revoked_at = self.revoked_at.isoformat()
        else:
            revoked_at = self.revoked_at

        summary_en = self.summary_en

        summary_sw = self.summary_sw

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "object": object_,
                "grantor": grantor,
                "purpose": purpose,
                "coverage": coverage,
                "scopes": scopes,
                "period_from": period_from,
                "period_to": period_to,
                "include_future": include_future,
                "counterparty": counterparty,
                "trade_count": trade_count,
                "status": status,
                "granted_at": granted_at,
                "expires_at": expires_at,
                "revoked_at": revoked_at,
                "summary_en": summary_en,
                "summary_sw": summary_sw,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.directory_party import DirectoryParty

        d = dict(src_dict)
        id = d.pop("id")

        object_ = cast(Literal["shared_grant"], d.pop("object"))
        if object_ != "shared_grant":
            raise ValueError(f"object must match const 'shared_grant', got '{object_}'")

        grantor = DirectoryParty.from_dict(d.pop("grantor"))

        purpose = check_purpose(d.pop("purpose"))

        coverage = check_shared_grant_coverage(d.pop("coverage"))

        scopes = []
        _scopes = d.pop("scopes")
        for scopes_item_data in _scopes:
            scopes_item = check_package(scopes_item_data)

            scopes.append(scopes_item)

        def _parse_period_from(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                period_from_type_0 = datetime.datetime.fromisoformat(data)

                return period_from_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        period_from = _parse_period_from(d.pop("period_from"))

        def _parse_period_to(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                period_to_type_0 = datetime.datetime.fromisoformat(data)

                return period_to_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        period_to = _parse_period_to(d.pop("period_to"))

        include_future = d.pop("include_future")

        def _parse_counterparty(data: object) -> DirectoryParty | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                counterparty_type_0 = DirectoryParty.from_dict(data)

                return counterparty_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DirectoryParty | None, data)

        counterparty = _parse_counterparty(d.pop("counterparty"))

        def _parse_trade_count(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        trade_count = _parse_trade_count(d.pop("trade_count"))

        status = check_shared_grant_status(d.pop("status"))

        granted_at = datetime.datetime.fromisoformat(d.pop("granted_at"))

        expires_at = datetime.datetime.fromisoformat(d.pop("expires_at"))

        def _parse_revoked_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                revoked_at_type_0 = datetime.datetime.fromisoformat(data)

                return revoked_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        revoked_at = _parse_revoked_at(d.pop("revoked_at"))

        summary_en = d.pop("summary_en")

        summary_sw = d.pop("summary_sw")

        shared_grant = cls(
            id=id,
            object_=object_,
            grantor=grantor,
            purpose=purpose,
            coverage=coverage,
            scopes=scopes,
            period_from=period_from,
            period_to=period_to,
            include_future=include_future,
            counterparty=counterparty,
            trade_count=trade_count,
            status=status,
            granted_at=granted_at,
            expires_at=expires_at,
            revoked_at=revoked_at,
            summary_en=summary_en,
            summary_sw=summary_sw,
        )

        return shared_grant
