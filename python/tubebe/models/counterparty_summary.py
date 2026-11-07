# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.counterparty_summary_verification_status import (
    CounterpartySummaryVerificationStatus,
    check_counterparty_summary_verification_status,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="CounterpartySummary")


@_attrs_define
class CounterpartySummary:
    """A party to an order, shipment or invoice, as a list row shows it (DS-231 (1)): only fields of the directory profile
    that GET /organizations/{organization_id} returns for a counterparty, so it never shows more than that profile (no
    tax PIN, registration number, GLN, address or contact). The names are withheld from AI agent credentials (agent
    projection; a sole trader's name is personal data, DS-207). Your own organisation appears the same way.

    """

    id: str
    """ The organisation ID (the same value as the object's *_id field). """
    display_name: str | Unset = UNSET
    """ The trading name, or the legal name when there is none: what to show. """
    legal_name: str | Unset = UNSET
    trading_name: str | Unset = UNSET
    trade_address: str | Unset = UNSET
    """ The organisation's primary active Trade Address. """
    country: str | Unset = UNSET
    verification_status: CounterpartySummaryVerificationStatus | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        display_name = self.display_name

        legal_name = self.legal_name

        trading_name = self.trading_name

        trade_address = self.trade_address

        country = self.country

        verification_status: str | Unset = UNSET
        if not isinstance(self.verification_status, Unset):
            verification_status = self.verification_status

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
            }
        )
        if display_name is not UNSET:
            field_dict["display_name"] = display_name
        if legal_name is not UNSET:
            field_dict["legal_name"] = legal_name
        if trading_name is not UNSET:
            field_dict["trading_name"] = trading_name
        if trade_address is not UNSET:
            field_dict["trade_address"] = trade_address
        if country is not UNSET:
            field_dict["country"] = country
        if verification_status is not UNSET:
            field_dict["verification_status"] = verification_status

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        display_name = d.pop("display_name", UNSET)

        legal_name = d.pop("legal_name", UNSET)

        trading_name = d.pop("trading_name", UNSET)

        trade_address = d.pop("trade_address", UNSET)

        country = d.pop("country", UNSET)

        _verification_status = d.pop("verification_status", UNSET)
        verification_status: CounterpartySummaryVerificationStatus | Unset
        if isinstance(_verification_status, Unset):
            verification_status = UNSET
        else:
            verification_status = check_counterparty_summary_verification_status(
                _verification_status
            )

        counterparty_summary = cls(
            id=id,
            display_name=display_name,
            legal_name=legal_name,
            trading_name=trading_name,
            trade_address=trade_address,
            country=country,
            verification_status=verification_status,
        )

        counterparty_summary.additional_properties = d
        return counterparty_summary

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
