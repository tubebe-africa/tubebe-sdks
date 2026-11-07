# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.payee_account_scheme import PayeeAccountScheme, check_payee_account_scheme
from ..types import UNSET, Unset

T = TypeVar("T", bound="PayeeAccount")


@_attrs_define
class PayeeAccount:
    """The seller's account to pay into (ISO 20022 CdtrAcct)."""

    scheme: PayeeAccountScheme
    identifier: str | Unset = UNSET
    """ Account number, IBAN, paybill or till number. Required in a request (422 otherwise) and always returned,
    except to an AI agent credential, which gets identifier_last3 instead (agent projection, MCP threat model R-06).
    """
    identifier_last3: str | Unset = UNSET
    """ Only in responses to an AI agent credential, in place of identifier: its last three characters (agent
    projection, R-06). """
    name: str | Unset = UNSET
    bank_code: str | Unset = UNSET
    """ Bank and branch code, or BIC. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        scheme: str = self.scheme

        identifier = self.identifier

        identifier_last3 = self.identifier_last3

        name = self.name

        bank_code = self.bank_code

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "scheme": scheme,
            }
        )
        if identifier is not UNSET:
            field_dict["identifier"] = identifier
        if identifier_last3 is not UNSET:
            field_dict["identifier_last3"] = identifier_last3
        if name is not UNSET:
            field_dict["name"] = name
        if bank_code is not UNSET:
            field_dict["bank_code"] = bank_code

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        scheme = check_payee_account_scheme(d.pop("scheme"))

        identifier = d.pop("identifier", UNSET)

        identifier_last3 = d.pop("identifier_last3", UNSET)

        name = d.pop("name", UNSET)

        bank_code = d.pop("bank_code", UNSET)

        payee_account = cls(
            scheme=scheme,
            identifier=identifier,
            identifier_last3=identifier_last3,
            name=name,
            bank_code=bank_code,
        )

        payee_account.additional_properties = d
        return payee_account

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
