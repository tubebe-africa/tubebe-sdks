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

from ..models.consent_grant_coverage import (
    ConsentGrantCoverage,
    check_consent_grant_coverage,
)
from ..models.consent_grant_granted_via import (
    ConsentGrantGrantedVia,
    check_consent_grant_granted_via,
)
from ..models.consent_grant_status import ConsentGrantStatus, check_consent_grant_status
from ..models.package import Package, check_package
from ..models.purpose import Purpose, check_purpose

if TYPE_CHECKING:
    from ..models.counterparty_summary import CounterpartySummary
    from ..models.grant_summary import GrantSummary
    from ..models.grant_trade import GrantTrade
    from ..models.named_party import NamedParty


T = TypeVar("T", bound="ConsentGrant")


@_attrs_define
class ConsentGrant:
    """A grant you gave: the recipient, purpose, which trades (coverage), the packages and until when. Immutable apart from
    revocation; it ends by itself at expires_at (status expired). status suspended: the recipient's registration is
    suspended, so nothing is shared.

    """

    id: str
    object_: Literal["consent_grant"]
    grantor_id: str
    grantee: NamedParty
    """ An organisation by its registered business name. """
    purpose: Purpose
    coverage: ConsentGrantCoverage
    trade_ids: list[str]
    """ coverage trades: the trades listed. """
    trades: list[GrantTrade]
    """ The trades of trade_ids by order number, other party and value (test run 2026-10-24), in the same order. """
    counterparty_id: None | str
    counterparty: CounterpartySummary | None
    """ coverage counterparty: that organisation by name; null otherwise. """
    period_from: datetime.datetime | None
    period_to: datetime.datetime | None
    include_future: bool
    scopes: list[Package]
    status: ConsentGrantStatus
    granted_at: datetime.datetime
    expires_at: datetime.datetime
    wording_version: str
    summary: GrantSummary
    """ The sentence the grantor confirmed, in English and Kiswahili, stored with the grant (DG-5.3). """
    granted_by_member: None | str
    """ Your member who granted it; null for a demo-network seed. """
    granted_via: ConsentGrantGrantedVia
    """ workspace: a person of yours, with step-up. demo_seed: written by the sandbox demo network's generator for
    the demo story (sandbox only). """
    revoked_at: datetime.datetime | None
    revocation_reason: None | str
    access_count: int
    last_accessed_at: datetime.datetime | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.counterparty_summary import CounterpartySummary

        id = self.id

        object_ = self.object_

        grantor_id = self.grantor_id

        grantee = self.grantee.to_dict()

        purpose: str = self.purpose

        coverage: str = self.coverage

        trade_ids = self.trade_ids

        trades = []
        for trades_item_data in self.trades:
            trades_item = trades_item_data.to_dict()
            trades.append(trades_item)

        counterparty_id: None | str
        counterparty_id = self.counterparty_id

        counterparty: dict[str, Any] | None
        if isinstance(self.counterparty, CounterpartySummary):
            counterparty = self.counterparty.to_dict()
        else:
            counterparty = self.counterparty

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

        scopes = []
        for scopes_item_data in self.scopes:
            scopes_item: str = scopes_item_data
            scopes.append(scopes_item)

        status: str = self.status

        granted_at = self.granted_at.isoformat()

        expires_at = self.expires_at.isoformat()

        wording_version = self.wording_version

        summary = self.summary.to_dict()

        granted_by_member: None | str
        granted_by_member = self.granted_by_member

        granted_via: str = self.granted_via

        revoked_at: None | str
        if isinstance(self.revoked_at, datetime.datetime):
            revoked_at = self.revoked_at.isoformat()
        else:
            revoked_at = self.revoked_at

        revocation_reason: None | str
        revocation_reason = self.revocation_reason

        access_count = self.access_count

        last_accessed_at: None | str
        if isinstance(self.last_accessed_at, datetime.datetime):
            last_accessed_at = self.last_accessed_at.isoformat()
        else:
            last_accessed_at = self.last_accessed_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "object": object_,
                "grantor_id": grantor_id,
                "grantee": grantee,
                "purpose": purpose,
                "coverage": coverage,
                "trade_ids": trade_ids,
                "trades": trades,
                "counterparty_id": counterparty_id,
                "counterparty": counterparty,
                "period_from": period_from,
                "period_to": period_to,
                "include_future": include_future,
                "scopes": scopes,
                "status": status,
                "granted_at": granted_at,
                "expires_at": expires_at,
                "wording_version": wording_version,
                "summary": summary,
                "granted_by_member": granted_by_member,
                "granted_via": granted_via,
                "revoked_at": revoked_at,
                "revocation_reason": revocation_reason,
                "access_count": access_count,
                "last_accessed_at": last_accessed_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.counterparty_summary import CounterpartySummary
        from ..models.grant_summary import GrantSummary
        from ..models.grant_trade import GrantTrade
        from ..models.named_party import NamedParty

        d = dict(src_dict)
        id = d.pop("id")

        object_ = cast(Literal["consent_grant"], d.pop("object"))
        if object_ != "consent_grant":
            raise ValueError(
                f"object must match const 'consent_grant', got '{object_}'"
            )

        grantor_id = d.pop("grantor_id")

        grantee = NamedParty.from_dict(d.pop("grantee"))

        purpose = check_purpose(d.pop("purpose"))

        coverage = check_consent_grant_coverage(d.pop("coverage"))

        trade_ids = cast(list[str], d.pop("trade_ids"))

        trades = []
        _trades = d.pop("trades")
        for trades_item_data in _trades:
            trades_item = GrantTrade.from_dict(trades_item_data)

            trades.append(trades_item)

        def _parse_counterparty_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        counterparty_id = _parse_counterparty_id(d.pop("counterparty_id"))

        def _parse_counterparty(data: object) -> CounterpartySummary | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                counterparty_type_0 = CounterpartySummary.from_dict(data)

                return counterparty_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CounterpartySummary | None, data)

        counterparty = _parse_counterparty(d.pop("counterparty"))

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

        scopes = []
        _scopes = d.pop("scopes")
        for scopes_item_data in _scopes:
            scopes_item = check_package(scopes_item_data)

            scopes.append(scopes_item)

        status = check_consent_grant_status(d.pop("status"))

        granted_at = datetime.datetime.fromisoformat(d.pop("granted_at"))

        expires_at = datetime.datetime.fromisoformat(d.pop("expires_at"))

        wording_version = d.pop("wording_version")

        summary = GrantSummary.from_dict(d.pop("summary"))

        def _parse_granted_by_member(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        granted_by_member = _parse_granted_by_member(d.pop("granted_by_member"))

        granted_via = check_consent_grant_granted_via(d.pop("granted_via"))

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

        def _parse_revocation_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        revocation_reason = _parse_revocation_reason(d.pop("revocation_reason"))

        access_count = d.pop("access_count")

        def _parse_last_accessed_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_accessed_at_type_0 = datetime.datetime.fromisoformat(data)

                return last_accessed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        last_accessed_at = _parse_last_accessed_at(d.pop("last_accessed_at"))

        consent_grant = cls(
            id=id,
            object_=object_,
            grantor_id=grantor_id,
            grantee=grantee,
            purpose=purpose,
            coverage=coverage,
            trade_ids=trade_ids,
            trades=trades,
            counterparty_id=counterparty_id,
            counterparty=counterparty,
            period_from=period_from,
            period_to=period_to,
            include_future=include_future,
            scopes=scopes,
            status=status,
            granted_at=granted_at,
            expires_at=expires_at,
            wording_version=wording_version,
            summary=summary,
            granted_by_member=granted_by_member,
            granted_via=granted_via,
            revoked_at=revoked_at,
            revocation_reason=revocation_reason,
            access_count=access_count,
            last_accessed_at=last_accessed_at,
        )

        consent_grant.additional_properties = d
        return consent_grant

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
