# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="SharedConsignmentCredentialsItem")


@_attrs_define
class SharedConsignmentCredentialsItem:
    kind: str | Unset = UNSET
    number: str | Unset = UNSET
    issuer: str | Unset = UNSET
    expires_on: str | Unset = UNSET
    validity: str | Unset = UNSET
    verification_status: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind

        number = self.number

        issuer = self.issuer

        expires_on = self.expires_on

        validity = self.validity

        verification_status = self.verification_status

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if kind is not UNSET:
            field_dict["kind"] = kind
        if number is not UNSET:
            field_dict["number"] = number
        if issuer is not UNSET:
            field_dict["issuer"] = issuer
        if expires_on is not UNSET:
            field_dict["expires_on"] = expires_on
        if validity is not UNSET:
            field_dict["validity"] = validity
        if verification_status is not UNSET:
            field_dict["verification_status"] = verification_status

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        kind = d.pop("kind", UNSET)

        number = d.pop("number", UNSET)

        issuer = d.pop("issuer", UNSET)

        expires_on = d.pop("expires_on", UNSET)

        validity = d.pop("validity", UNSET)

        verification_status = d.pop("verification_status", UNSET)

        shared_consignment_credentials_item = cls(
            kind=kind,
            number=number,
            issuer=issuer,
            expires_on=expires_on,
            validity=validity,
            verification_status=verification_status,
        )

        return shared_consignment_credentials_item
