# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.document_kind import DocumentKind, check_document_kind
from ..types import UNSET, Unset

T = TypeVar("T", bound="ConsignmentDocumentAdd")


@_attrs_define
class ConsignmentDocumentAdd:
    kind: DocumentKind
    number: str
    issuer: str | Unset = UNSET
    issued_on: datetime.date | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        kind: str = self.kind

        number = self.number

        issuer = self.issuer

        issued_on: str | Unset = UNSET
        if not isinstance(self.issued_on, Unset):
            issued_on = self.issued_on.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "kind": kind,
                "number": number,
            }
        )
        if issuer is not UNSET:
            field_dict["issuer"] = issuer
        if issued_on is not UNSET:
            field_dict["issued_on"] = issued_on

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        kind = check_document_kind(d.pop("kind"))

        number = d.pop("number")

        issuer = d.pop("issuer", UNSET)

        _issued_on = d.pop("issued_on", UNSET)
        issued_on: datetime.date | Unset
        if isinstance(_issued_on, Unset):
            issued_on = UNSET
        else:
            issued_on = datetime.date.fromisoformat(_issued_on)

        consignment_document_add = cls(
            kind=kind,
            number=number,
            issuer=issuer,
            issued_on=issued_on,
        )

        return consignment_document_add
