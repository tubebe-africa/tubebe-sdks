# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.integration_message_create_direction import (
    IntegrationMessageCreateDirection,
    check_integration_message_create_direction,
)
from ..models.integration_message_create_document_type import (
    IntegrationMessageCreateDocumentType,
    check_integration_message_create_document_type,
)
from ..models.integration_message_create_state import (
    IntegrationMessageCreateState,
    check_integration_message_create_state,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="IntegrationMessageCreate")


@_attrs_define
class IntegrationMessageCreate:
    """The same external_id on the same connection updates the message (200), so a connector may record each step."""

    connection_id: str
    external_id: str
    direction: IntegrationMessageCreateDirection
    sha256: str
    """ Of the message content, which Tubebe never receives. """
    state: IntegrationMessageCreateState
    """ dead_lettered and replay_requested are Tubebe's: set by a final attempt and a replay request. """
    template: str | Unset = UNSET
    document_type: IntegrationMessageCreateDocumentType | Unset = UNSET
    document_number: str | Unset = UNSET
    partner: str | Unset = UNSET
    request_id: str | Unset = UNSET
    correlation_id: str | Unset = UNSET
    trade_id: str | Unset = UNSET
    event_id: str | Unset = UNSET
    size_bytes: int | Unset = UNSET
    dropped_fields: list[str] | Unset = UNSET
    last_error: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        connection_id = self.connection_id

        external_id = self.external_id

        direction: str = self.direction

        sha256 = self.sha256

        state: str = self.state

        template = self.template

        document_type: str | Unset = UNSET
        if not isinstance(self.document_type, Unset):
            document_type = self.document_type

        document_number = self.document_number

        partner = self.partner

        request_id = self.request_id

        correlation_id = self.correlation_id

        trade_id = self.trade_id

        event_id = self.event_id

        size_bytes = self.size_bytes

        dropped_fields: list[str] | Unset = UNSET
        if not isinstance(self.dropped_fields, Unset):
            dropped_fields = self.dropped_fields

        last_error = self.last_error

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "connection_id": connection_id,
                "external_id": external_id,
                "direction": direction,
                "sha256": sha256,
                "state": state,
            }
        )
        if template is not UNSET:
            field_dict["template"] = template
        if document_type is not UNSET:
            field_dict["document_type"] = document_type
        if document_number is not UNSET:
            field_dict["document_number"] = document_number
        if partner is not UNSET:
            field_dict["partner"] = partner
        if request_id is not UNSET:
            field_dict["request_id"] = request_id
        if correlation_id is not UNSET:
            field_dict["correlation_id"] = correlation_id
        if trade_id is not UNSET:
            field_dict["trade_id"] = trade_id
        if event_id is not UNSET:
            field_dict["event_id"] = event_id
        if size_bytes is not UNSET:
            field_dict["size_bytes"] = size_bytes
        if dropped_fields is not UNSET:
            field_dict["dropped_fields"] = dropped_fields
        if last_error is not UNSET:
            field_dict["last_error"] = last_error

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        connection_id = d.pop("connection_id")

        external_id = d.pop("external_id")

        direction = check_integration_message_create_direction(d.pop("direction"))

        sha256 = d.pop("sha256")

        state = check_integration_message_create_state(d.pop("state"))

        template = d.pop("template", UNSET)

        _document_type = d.pop("document_type", UNSET)
        document_type: IntegrationMessageCreateDocumentType | Unset
        if isinstance(_document_type, Unset):
            document_type = UNSET
        else:
            document_type = check_integration_message_create_document_type(
                _document_type
            )

        document_number = d.pop("document_number", UNSET)

        partner = d.pop("partner", UNSET)

        request_id = d.pop("request_id", UNSET)

        correlation_id = d.pop("correlation_id", UNSET)

        trade_id = d.pop("trade_id", UNSET)

        event_id = d.pop("event_id", UNSET)

        size_bytes = d.pop("size_bytes", UNSET)

        dropped_fields = cast(list[str], d.pop("dropped_fields", UNSET))

        last_error = d.pop("last_error", UNSET)

        integration_message_create = cls(
            connection_id=connection_id,
            external_id=external_id,
            direction=direction,
            sha256=sha256,
            state=state,
            template=template,
            document_type=document_type,
            document_number=document_number,
            partner=partner,
            request_id=request_id,
            correlation_id=correlation_id,
            trade_id=trade_id,
            event_id=event_id,
            size_bytes=size_bytes,
            dropped_fields=dropped_fields,
            last_error=last_error,
        )

        return integration_message_create
