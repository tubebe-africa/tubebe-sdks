# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.consignment_documents_item_source import (
    ConsignmentDocumentsItemSource,
    check_consignment_documents_item_source,
)
from ..models.consignment_documents_item_verification_status import (
    ConsignmentDocumentsItemVerificationStatus,
    check_consignment_documents_item_verification_status,
)
from ..models.document_kind import DocumentKind, check_document_kind
from ..types import UNSET, Unset

T = TypeVar("T", bound="ConsignmentDocumentsItem")


@_attrs_define
class ConsignmentDocumentsItem:
    id: str | Unset = UNSET
    kind: DocumentKind | Unset = UNSET
    number: str | Unset = UNSET
    issuer: None | str | Unset = UNSET
    issued_on: datetime.date | None | Unset = UNSET
    source: ConsignmentDocumentsItemSource | Unset = UNSET
    external_reference: None | str | Unset = UNSET
    verification_status: ConsignmentDocumentsItemVerificationStatus | Unset = UNSET
    verified_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        kind: str | Unset = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind

        number = self.number

        issuer: None | str | Unset
        if isinstance(self.issuer, Unset):
            issuer = UNSET
        else:
            issuer = self.issuer

        issued_on: None | str | Unset
        if isinstance(self.issued_on, Unset):
            issued_on = UNSET
        elif isinstance(self.issued_on, datetime.date):
            issued_on = self.issued_on.isoformat()
        else:
            issued_on = self.issued_on

        source: str | Unset = UNSET
        if not isinstance(self.source, Unset):
            source = self.source

        external_reference: None | str | Unset
        if isinstance(self.external_reference, Unset):
            external_reference = UNSET
        else:
            external_reference = self.external_reference

        verification_status: str | Unset = UNSET
        if not isinstance(self.verification_status, Unset):
            verification_status = self.verification_status

        verified_at: None | str | Unset
        if isinstance(self.verified_at, Unset):
            verified_at = UNSET
        elif isinstance(self.verified_at, datetime.datetime):
            verified_at = self.verified_at.isoformat()
        else:
            verified_at = self.verified_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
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
        if external_reference is not UNSET:
            field_dict["external_reference"] = external_reference
        if verification_status is not UNSET:
            field_dict["verification_status"] = verification_status
        if verified_at is not UNSET:
            field_dict["verified_at"] = verified_at

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        _kind = d.pop("kind", UNSET)
        kind: DocumentKind | Unset
        if isinstance(_kind, Unset):
            kind = UNSET
        else:
            kind = check_document_kind(_kind)

        number = d.pop("number", UNSET)

        def _parse_issuer(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        issuer = _parse_issuer(d.pop("issuer", UNSET))

        def _parse_issued_on(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_nullable_date_type_0 = datetime.date.fromisoformat(
                    data
                )

                return componentsschemas_nullable_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        issued_on = _parse_issued_on(d.pop("issued_on", UNSET))

        _source = d.pop("source", UNSET)
        source: ConsignmentDocumentsItemSource | Unset
        if isinstance(_source, Unset):
            source = UNSET
        else:
            source = check_consignment_documents_item_source(_source)

        def _parse_external_reference(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        external_reference = _parse_external_reference(
            d.pop("external_reference", UNSET)
        )

        _verification_status = d.pop("verification_status", UNSET)
        verification_status: ConsignmentDocumentsItemVerificationStatus | Unset
        if isinstance(_verification_status, Unset):
            verification_status = UNSET
        else:
            verification_status = check_consignment_documents_item_verification_status(
                _verification_status
            )

        def _parse_verified_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_nullable_timestamp_type_0 = (
                    datetime.datetime.fromisoformat(data)
                )

                return componentsschemas_nullable_timestamp_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        verified_at = _parse_verified_at(d.pop("verified_at", UNSET))

        consignment_documents_item = cls(
            id=id,
            kind=kind,
            number=number,
            issuer=issuer,
            issued_on=issued_on,
            source=source,
            external_reference=external_reference,
            verification_status=verification_status,
            verified_at=verified_at,
        )

        consignment_documents_item.additional_properties = d
        return consignment_documents_item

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
