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

from ..models.integration_exception_code import (
    IntegrationExceptionCode,
    check_integration_exception_code,
)
from ..models.integration_exception_direction import (
    IntegrationExceptionDirection,
    check_integration_exception_direction,
)
from ..models.integration_exception_document_type_type_1 import (
    IntegrationExceptionDocumentTypeType1,
    check_integration_exception_document_type_type_1,
)
from ..models.integration_exception_document_type_type_2_type_1 import (
    IntegrationExceptionDocumentTypeType2Type1,
    check_integration_exception_document_type_type_2_type_1,
)
from ..models.integration_exception_document_type_type_3_type_1 import (
    IntegrationExceptionDocumentTypeType3Type1,
    check_integration_exception_document_type_type_3_type_1,
)
from ..models.integration_exception_source import (
    IntegrationExceptionSource,
    check_integration_exception_source,
)
from ..models.integration_exception_stage import (
    IntegrationExceptionStage,
    check_integration_exception_stage,
)
from ..models.integration_exception_status import (
    IntegrationExceptionStatus,
    check_integration_exception_status,
)

if TYPE_CHECKING:
    from ..models.integration_message_ref import IntegrationMessageRef


T = TypeVar("T", bound="IntegrationException")


@_attrs_define
class IntegrationException:
    """Something a connector could not sync, which a person or a rule must resolve. It names the connection and direction,
    the business document by type and number, the stage it failed at, a catalogued code, whose fault it is (source) with
    the source system's own code kept verbatim, the Tubebe objects involved and the connector's stored message by
    reference. Trade documents only: never a payment.

    """

    id: str
    object_: Literal["integration_exception"]
    connection_id: str
    direction: IntegrationExceptionDirection
    """ inbound: from the external system to Tubebe; outbound: from Tubebe to it. """
    document_type: (
        IntegrationExceptionDocumentTypeType1
        | IntegrationExceptionDocumentTypeType2Type1
        | IntegrationExceptionDocumentTypeType3Type1
        | None
    )
    document_number: None | str
    """ The document's number in the external system (a PO or invoice number). """
    partner: None | str
    """ The trading partner's name, as the document names it. """
    stage: IntegrationExceptionStage
    code: IntegrationExceptionCode
    """ Clients must tolerate new values. unmapped_product: a Tubebe product has no counterpart in the external
    system (create it there, or link the existing record to the Tubebe product named in related). stock_sync_stale
    is raised by Tubebe (source tubebe), never reported: an outlet whose stock of record is this connection's system
    had no successful sync within its staleness threshold (related names the location); its balances read stale. """
    detail: str
    """ What went wrong, for a person. """
    source: IntegrationExceptionSource
    """ Whose fault it is: Tubebe, the connector, or the external system. """
    source_code: None | str
    """ The external system's own error code, verbatim. """
    related: list[str]
    """ IDs of the Tubebe trade objects involved (orders, products, offers, locations, shipments, deliveries,
    invoices, stock items and movements, reservations, transfers, trades). An exception that stands for several
    reports (occurrences above 1) collects the IDs of each, first come first, at most 100. """
    message_ref: IntegrationMessageRef | None
    """ The message of the first report. """
    fingerprint: None | str
    """ The root cause as the connector reported it. At most one open or retrying exception per connection and
    fingerprint. """
    occurrences: int
    """ How many reports this exception stands for: while it is open, a report with the same fingerprint (the same
    cause on another order) adds its related IDs here and counts, instead of raising a new exception. """
    status: IntegrationExceptionStatus
    resolution: None | str
    """ What was found and done; set when resolved or ignored. """
    resolved_at: datetime.datetime | None
    created_at: datetime.datetime
    updated_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.integration_message_ref import (
            IntegrationMessageRef,
        )

        id = self.id

        object_ = self.object_

        connection_id = self.connection_id

        direction: str = self.direction

        document_type: None | str
        if (
            isinstance(self.document_type, str)
            or isinstance(self.document_type, str)
            or isinstance(self.document_type, str)
        ):
            document_type = self.document_type
        else:
            document_type = self.document_type

        document_number: None | str
        document_number = self.document_number

        partner: None | str
        partner = self.partner

        stage: str = self.stage

        code: str = self.code

        detail = self.detail

        source: str = self.source

        source_code: None | str
        source_code = self.source_code

        related = self.related

        message_ref: dict[str, Any] | None
        if isinstance(self.message_ref, IntegrationMessageRef):
            message_ref = self.message_ref.to_dict()
        else:
            message_ref = self.message_ref

        fingerprint: None | str
        fingerprint = self.fingerprint

        occurrences = self.occurrences

        status: str = self.status

        resolution: None | str
        resolution = self.resolution

        resolved_at: None | str
        if isinstance(self.resolved_at, datetime.datetime):
            resolved_at = self.resolved_at.isoformat()
        else:
            resolved_at = self.resolved_at

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "object": object_,
                "connection_id": connection_id,
                "direction": direction,
                "document_type": document_type,
                "document_number": document_number,
                "partner": partner,
                "stage": stage,
                "code": code,
                "detail": detail,
                "source": source,
                "source_code": source_code,
                "related": related,
                "message_ref": message_ref,
                "fingerprint": fingerprint,
                "occurrences": occurrences,
                "status": status,
                "resolution": resolution,
                "resolved_at": resolved_at,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.integration_message_ref import (
            IntegrationMessageRef,
        )

        d = dict(src_dict)
        id = d.pop("id")

        object_ = cast(Literal["integration_exception"], d.pop("object"))
        if object_ != "integration_exception":
            raise ValueError(
                f"object must match const 'integration_exception', got '{object_}'"
            )

        connection_id = d.pop("connection_id")

        direction = check_integration_exception_direction(d.pop("direction"))

        def _parse_document_type(
            data: object,
        ) -> (
            IntegrationExceptionDocumentTypeType1
            | IntegrationExceptionDocumentTypeType2Type1
            | IntegrationExceptionDocumentTypeType3Type1
            | None
        ):
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                document_type_type_1 = check_integration_exception_document_type_type_1(
                    data
                )

                return document_type_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                document_type_type_2_type_1 = (
                    check_integration_exception_document_type_type_2_type_1(data)
                )

                return document_type_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                document_type_type_3_type_1 = (
                    check_integration_exception_document_type_type_3_type_1(data)
                )

                return document_type_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                IntegrationExceptionDocumentTypeType1
                | IntegrationExceptionDocumentTypeType2Type1
                | IntegrationExceptionDocumentTypeType3Type1
                | None,
                data,
            )

        document_type = _parse_document_type(d.pop("document_type"))

        def _parse_document_number(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        document_number = _parse_document_number(d.pop("document_number"))

        def _parse_partner(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        partner = _parse_partner(d.pop("partner"))

        stage = check_integration_exception_stage(d.pop("stage"))

        code = check_integration_exception_code(d.pop("code"))

        detail = d.pop("detail")

        source = check_integration_exception_source(d.pop("source"))

        def _parse_source_code(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        source_code = _parse_source_code(d.pop("source_code"))

        related = cast(list[str], d.pop("related"))

        def _parse_message_ref(data: object) -> IntegrationMessageRef | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                message_ref_type_0 = IntegrationMessageRef.from_dict(data)

                return message_ref_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(IntegrationMessageRef | None, data)

        message_ref = _parse_message_ref(d.pop("message_ref"))

        def _parse_fingerprint(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        fingerprint = _parse_fingerprint(d.pop("fingerprint"))

        occurrences = d.pop("occurrences")

        status = check_integration_exception_status(d.pop("status"))

        def _parse_resolution(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        resolution = _parse_resolution(d.pop("resolution"))

        def _parse_resolved_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                resolved_at_type_0 = datetime.datetime.fromisoformat(data)

                return resolved_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        resolved_at = _parse_resolved_at(d.pop("resolved_at"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        integration_exception = cls(
            id=id,
            object_=object_,
            connection_id=connection_id,
            direction=direction,
            document_type=document_type,
            document_number=document_number,
            partner=partner,
            stage=stage,
            code=code,
            detail=detail,
            source=source,
            source_code=source_code,
            related=related,
            message_ref=message_ref,
            fingerprint=fingerprint,
            occurrences=occurrences,
            status=status,
            resolution=resolution,
            resolved_at=resolved_at,
            created_at=created_at,
            updated_at=updated_at,
        )

        integration_exception.additional_properties = d
        return integration_exception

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
