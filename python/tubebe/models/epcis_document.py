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

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.epcis_document_epcis_body import EPCISDocumentEpcisBody
    from ..models.epcis_document_epcis_header import EPCISDocumentEpcisHeader
    from ..models.epcis_document_tubebeconsignment import EPCISDocumentTubebeconsignment


T = TypeVar("T", bound="EPCISDocument")


@_attrs_define
class EPCISDocument:
    """An EPCIS 2.0 EPCISDocument in JSON-LD with its own @context (GS1 Digital Link identifiers). Rendered from the same
    projection the reader may see. Not validated against the EPCIS 2.0 JSON schema: no conformance is claimed.

    """

    context: list[Any]
    type_: Literal["EPCISDocument"]
    schema_version: str
    creation_date: datetime.datetime
    epcis_body: EPCISDocumentEpcisBody
    epcis_header: EPCISDocumentEpcisHeader | Unset = UNSET
    tubebeconsignment: EPCISDocumentTubebeconsignment | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        context = self.context

        type_ = self.type_

        schema_version = self.schema_version

        creation_date = self.creation_date.isoformat()

        epcis_body = self.epcis_body.to_dict()

        epcis_header: dict[str, Any] | Unset = UNSET
        if not isinstance(self.epcis_header, Unset):
            epcis_header = self.epcis_header.to_dict()

        tubebeconsignment: dict[str, Any] | Unset = UNSET
        if not isinstance(self.tubebeconsignment, Unset):
            tubebeconsignment = self.tubebeconsignment.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "@context": context,
                "type": type_,
                "schemaVersion": schema_version,
                "creationDate": creation_date,
                "epcisBody": epcis_body,
            }
        )
        if epcis_header is not UNSET:
            field_dict["epcisHeader"] = epcis_header
        if tubebeconsignment is not UNSET:
            field_dict["tubebe:consignment"] = tubebeconsignment

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.epcis_document_epcis_body import (
            EPCISDocumentEpcisBody,
        )
        from ..models.epcis_document_epcis_header import (
            EPCISDocumentEpcisHeader,
        )
        from ..models.epcis_document_tubebeconsignment import (
            EPCISDocumentTubebeconsignment,
        )

        d = dict(src_dict)
        context = cast(list[Any], d.pop("@context"))

        type_ = cast(Literal["EPCISDocument"], d.pop("type"))
        if type_ != "EPCISDocument":
            raise ValueError(f"type must match const 'EPCISDocument', got '{type_}'")

        schema_version = d.pop("schemaVersion")

        creation_date = datetime.datetime.fromisoformat(d.pop("creationDate"))

        epcis_body = EPCISDocumentEpcisBody.from_dict(d.pop("epcisBody"))

        _epcis_header = d.pop("epcisHeader", UNSET)
        epcis_header: EPCISDocumentEpcisHeader | Unset
        if isinstance(_epcis_header, Unset):
            epcis_header = UNSET
        else:
            epcis_header = EPCISDocumentEpcisHeader.from_dict(_epcis_header)

        _tubebeconsignment = d.pop("tubebe:consignment", UNSET)
        tubebeconsignment: EPCISDocumentTubebeconsignment | Unset
        if isinstance(_tubebeconsignment, Unset):
            tubebeconsignment = UNSET
        else:
            tubebeconsignment = EPCISDocumentTubebeconsignment.from_dict(
                _tubebeconsignment
            )

        epcis_document = cls(
            context=context,
            type_=type_,
            schema_version=schema_version,
            creation_date=creation_date,
            epcis_body=epcis_body,
            epcis_header=epcis_header,
            tubebeconsignment=tubebeconsignment,
        )

        epcis_document.additional_properties = d
        return epcis_document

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
