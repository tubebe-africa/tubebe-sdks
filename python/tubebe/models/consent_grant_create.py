# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.consent_grant_create_coverage import (
    ConsentGrantCreateCoverage,
    check_consent_grant_create_coverage,
)
from ..models.package import Package, check_package
from ..models.purpose import Purpose, check_purpose
from ..types import UNSET, Unset

T = TypeVar("T", bound="ConsentGrantCreate")


@_attrs_define
class ConsentGrantCreate:
    grantee_id: str
    """ An eligible recipient (GET /consent/grantees). """
    purpose: Purpose
    coverage: ConsentGrantCreateCoverage
    """ trades: the trade_ids listed (Finance: exactly one). counterparty: all your trades with counterparty_id.
    all: all your trades. """
    scopes: list[Package]
    """ trade_summary is always added. invoice_lines and payment_status need invoice_summary. """
    trade_ids: list[str] | Unset = UNSET
    counterparty_id: str | Unset = UNSET
    period_from: datetime.datetime | Unset = UNSET
    """ counterparty or all: trades established from (inclusive). """
    period_to: datetime.datetime | Unset = UNSET
    """ counterparty or all: trades established before (exclusive). """
    include_future: bool | Unset = UNSET
    """ counterparty or all: also trades established after the grant, until it ends. Default false. """
    expires_at: datetime.datetime | Unset = UNSET
    """ Default 90 days from now; at most 12 months (CA-6). """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        grantee_id = self.grantee_id

        purpose: str = self.purpose

        coverage: str = self.coverage

        scopes = []
        for scopes_item_data in self.scopes:
            scopes_item: str = scopes_item_data
            scopes.append(scopes_item)

        trade_ids: list[str] | Unset = UNSET
        if not isinstance(self.trade_ids, Unset):
            trade_ids = self.trade_ids

        counterparty_id = self.counterparty_id

        period_from: str | Unset = UNSET
        if not isinstance(self.period_from, Unset):
            period_from = self.period_from.isoformat()

        period_to: str | Unset = UNSET
        if not isinstance(self.period_to, Unset):
            period_to = self.period_to.isoformat()

        include_future = self.include_future

        expires_at: str | Unset = UNSET
        if not isinstance(self.expires_at, Unset):
            expires_at = self.expires_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "grantee_id": grantee_id,
                "purpose": purpose,
                "coverage": coverage,
                "scopes": scopes,
            }
        )
        if trade_ids is not UNSET:
            field_dict["trade_ids"] = trade_ids
        if counterparty_id is not UNSET:
            field_dict["counterparty_id"] = counterparty_id
        if period_from is not UNSET:
            field_dict["period_from"] = period_from
        if period_to is not UNSET:
            field_dict["period_to"] = period_to
        if include_future is not UNSET:
            field_dict["include_future"] = include_future
        if expires_at is not UNSET:
            field_dict["expires_at"] = expires_at

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        grantee_id = d.pop("grantee_id")

        purpose = check_purpose(d.pop("purpose"))

        coverage = check_consent_grant_create_coverage(d.pop("coverage"))

        scopes = []
        _scopes = d.pop("scopes")
        for scopes_item_data in _scopes:
            scopes_item = check_package(scopes_item_data)

            scopes.append(scopes_item)

        trade_ids = cast(list[str], d.pop("trade_ids", UNSET))

        counterparty_id = d.pop("counterparty_id", UNSET)

        _period_from = d.pop("period_from", UNSET)
        period_from: datetime.datetime | Unset
        if isinstance(_period_from, Unset):
            period_from = UNSET
        else:
            period_from = datetime.datetime.fromisoformat(_period_from)

        _period_to = d.pop("period_to", UNSET)
        period_to: datetime.datetime | Unset
        if isinstance(_period_to, Unset):
            period_to = UNSET
        else:
            period_to = datetime.datetime.fromisoformat(_period_to)

        include_future = d.pop("include_future", UNSET)

        _expires_at = d.pop("expires_at", UNSET)
        expires_at: datetime.datetime | Unset
        if isinstance(_expires_at, Unset):
            expires_at = UNSET
        else:
            expires_at = datetime.datetime.fromisoformat(_expires_at)

        consent_grant_create = cls(
            grantee_id=grantee_id,
            purpose=purpose,
            coverage=coverage,
            scopes=scopes,
            trade_ids=trade_ids,
            counterparty_id=counterparty_id,
            period_from=period_from,
            period_to=period_to,
            include_future=include_future,
            expires_at=expires_at,
        )

        consent_grant_create.additional_properties = d
        return consent_grant_create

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
