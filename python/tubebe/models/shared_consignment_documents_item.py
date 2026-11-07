# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="SharedConsignmentDocumentsItem")


@_attrs_define
class SharedConsignmentDocumentsItem:
    id: str | Unset = UNSET
    kind: str | Unset = UNSET
    number: str | Unset = UNSET
    issuer: str | Unset = UNSET
    issued_on: str | Unset = UNSET
    source: str | Unset = UNSET
    verification_status: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        kind = self.kind

        number = self.number

        issuer = self.issuer

        issued_on = self.issued_on

        source = self.source

        verification_status = self.verification_status

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if kind is not UNSET:
            field_dict["kind"] = kind
        if number is not UNSET:
            field_dict["number"] = number
        if issuer is not UNSET:
            field_dict["issuer"] = issuer
        if issued_on is not UNSET:
            field_dict["issued_on"] = issued_on
        if source is not UNSET:
            field_dict["source"] = source
        if verification_status is not UNSET:
            field_dict["verification_status"] = verification_status

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        kind = d.pop("kind", UNSET)

        number = d.pop("number", UNSET)

        issuer = d.pop("issuer", UNSET)

        issued_on = d.pop("issued_on", UNSET)

        source = d.pop("source", UNSET)

        verification_status = d.pop("verification_status", UNSET)

        shared_consignment_documents_item = cls(
            id=id,
            kind=kind,
            number=number,
            issuer=issuer,
            issued_on=issued_on,
            source=source,
            verification_status=verification_status,
        )

        return shared_consignment_documents_item
