# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.integration_exception_report_code import (
    IntegrationExceptionReportCode,
    check_integration_exception_report_code,
)
from ..models.integration_exception_report_direction import (
    IntegrationExceptionReportDirection,
    check_integration_exception_report_direction,
)
from ..models.integration_exception_report_document_type import (
    IntegrationExceptionReportDocumentType,
    check_integration_exception_report_document_type,
)
from ..models.integration_exception_report_source import (
    IntegrationExceptionReportSource,
    check_integration_exception_report_source,
)
from ..models.integration_exception_report_stage import (
    IntegrationExceptionReportStage,
    check_integration_exception_report_stage,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.integration_message_ref import IntegrationMessageRef


T = TypeVar("T", bound="IntegrationExceptionReport")


@_attrs_define
class IntegrationExceptionReport:
    connection_id: str
    """ One of your connections that is not disabled. """
    direction: IntegrationExceptionReportDirection
    stage: IntegrationExceptionReportStage
    code: IntegrationExceptionReportCode
    detail: str
    source: IntegrationExceptionReportSource
    document_type: IntegrationExceptionReportDocumentType | Unset = UNSET
    document_number: str | Unset = UNSET
    partner: str | Unset = UNSET
    source_code: str | Unset = UNSET
    related: list[str] | Unset = UNSET
    message_ref: IntegrationMessageRef | Unset = UNSET
    """ The connector's own stored message, by its ID and SHA-256 (lowercase hex). Never the content. """
    fingerprint: str | Unset = UNSET
    """ The root cause, derived by the connector from the problem itself (never the document), so the same unmapped
    product or customer gives the same value on every order. While an exception with this fingerprint is open or
    retrying on the connection, the report is added to it (200, occurrences counted, related IDs appended) instead
    of raising a new one (201). """

    def to_dict(self) -> dict[str, Any]:
        connection_id = self.connection_id

        direction: str = self.direction

        stage: str = self.stage

        code: str = self.code

        detail = self.detail

        source: str = self.source

        document_type: str | Unset = UNSET
        if not isinstance(self.document_type, Unset):
            document_type = self.document_type

        document_number = self.document_number

        partner = self.partner

        source_code = self.source_code

        related: list[str] | Unset = UNSET
        if not isinstance(self.related, Unset):
            related = self.related

        message_ref: dict[str, Any] | Unset = UNSET
        if not isinstance(self.message_ref, Unset):
            message_ref = self.message_ref.to_dict()

        fingerprint = self.fingerprint

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "connection_id": connection_id,
                "direction": direction,
                "stage": stage,
                "code": code,
                "detail": detail,
                "source": source,
            }
        )
        if document_type is not UNSET:
            field_dict["document_type"] = document_type
        if document_number is not UNSET:
            field_dict["document_number"] = document_number
        if partner is not UNSET:
            field_dict["partner"] = partner
        if source_code is not UNSET:
            field_dict["source_code"] = source_code
        if related is not UNSET:
            field_dict["related"] = related
        if message_ref is not UNSET:
            field_dict["message_ref"] = message_ref
        if fingerprint is not UNSET:
            field_dict["fingerprint"] = fingerprint

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.integration_message_ref import (
            IntegrationMessageRef,
        )

        d = dict(src_dict)
        connection_id = d.pop("connection_id")

        direction = check_integration_exception_report_direction(d.pop("direction"))

        stage = check_integration_exception_report_stage(d.pop("stage"))

        code = check_integration_exception_report_code(d.pop("code"))

        detail = d.pop("detail")

        source = check_integration_exception_report_source(d.pop("source"))

        _document_type = d.pop("document_type", UNSET)
        document_type: IntegrationExceptionReportDocumentType | Unset
        if isinstance(_document_type, Unset):
            document_type = UNSET
        else:
            document_type = check_integration_exception_report_document_type(
                _document_type
            )

        document_number = d.pop("document_number", UNSET)

        partner = d.pop("partner", UNSET)

        source_code = d.pop("source_code", UNSET)

        related = cast(list[str], d.pop("related", UNSET))

        _message_ref = d.pop("message_ref", UNSET)
        message_ref: IntegrationMessageRef | Unset
        if isinstance(_message_ref, Unset):
            message_ref = UNSET
        else:
            message_ref = IntegrationMessageRef.from_dict(_message_ref)

        fingerprint = d.pop("fingerprint", UNSET)

        integration_exception_report = cls(
            connection_id=connection_id,
            direction=direction,
            stage=stage,
            code=code,
            detail=detail,
            source=source,
            document_type=document_type,
            document_number=document_number,
            partner=partner,
            source_code=source_code,
            related=related,
            message_ref=message_ref,
            fingerprint=fingerprint,
        )

        return integration_exception_report
