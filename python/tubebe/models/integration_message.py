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

from ..models.integration_message_direction import (
    IntegrationMessageDirection,
    check_integration_message_direction,
)
from ..models.integration_message_document_type_type_1 import (
    IntegrationMessageDocumentTypeType1,
    check_integration_message_document_type_type_1,
)
from ..models.integration_message_document_type_type_2_type_1 import (
    IntegrationMessageDocumentTypeType2Type1,
    check_integration_message_document_type_type_2_type_1,
)
from ..models.integration_message_document_type_type_3_type_1 import (
    IntegrationMessageDocumentTypeType3Type1,
    check_integration_message_document_type_type_3_type_1,
)
from ..models.integration_message_state import (
    IntegrationMessageState,
    check_integration_message_state,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.integration_message_attempt import IntegrationMessageAttempt


T = TypeVar("T", bound="IntegrationMessage")


@_attrs_define
class IntegrationMessage:
    """A message a connector handled (an event it delivered, a source record it applied), recorded by the connector
    wherever it runs, by its own ID per connection. Its content is never stored: its SHA-256 and size only. The state is
    the connector's (received, parsed, mapped, applied, delivered, skipped, failed), or Tubebe's: dead_lettered after a
    final failed attempt, replay_requested after a replay request.

    """

    id: str
    object_: Literal["integration_message"]
    connection_id: str
    external_id: str
    """ The connector's own ID of the message: an event ID, or a source record with its version. """
    direction: IntegrationMessageDirection
    template: None | str
    """ The mapping template and version it used. """
    document_type: (
        IntegrationMessageDocumentTypeType1
        | IntegrationMessageDocumentTypeType2Type1
        | IntegrationMessageDocumentTypeType3Type1
        | None
    )
    document_number: None | str
    """ The business document's number: a PO, despatch or invoice number. """
    partner: None | str
    request_id: None | str
    """ The Tubebe API request that caused it or that it made. """
    correlation_id: None | str
    """ The tubebecorrelationid of the event behind it. """
    trade_id: None | str
    event_id: None | str
    sha256: str
    size_bytes: int | None
    state: IntegrationMessageState
    """ Clients must tolerate new values. """
    attempts: int
    dropped_fields: list[str]
    """ The fields left out under allow_partial, exactly. """
    last_error: None | str
    exception_id: None | str
    """ The integration exception its dead letter raised. """
    replay_reason: None | str
    replay_requested_by: None | str
    """ Who asked for the replay: a membership ID, or the client of a connector. """
    replay_requested_at: datetime.datetime | None
    created_at: datetime.datetime
    updated_at: datetime.datetime
    attempt_list: list[IntegrationMessageAttempt] | Unset = UNSET
    """ Every attempt, in order: present on a single message, not in lists. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        object_ = self.object_

        connection_id = self.connection_id

        external_id = self.external_id

        direction: str = self.direction

        template: None | str
        template = self.template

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

        request_id: None | str
        request_id = self.request_id

        correlation_id: None | str
        correlation_id = self.correlation_id

        trade_id: None | str
        trade_id = self.trade_id

        event_id: None | str
        event_id = self.event_id

        sha256 = self.sha256

        size_bytes: int | None
        size_bytes = self.size_bytes

        state: str = self.state

        attempts = self.attempts

        dropped_fields = self.dropped_fields

        last_error: None | str
        last_error = self.last_error

        exception_id: None | str
        exception_id = self.exception_id

        replay_reason: None | str
        replay_reason = self.replay_reason

        replay_requested_by: None | str
        replay_requested_by = self.replay_requested_by

        replay_requested_at: None | str
        if isinstance(self.replay_requested_at, datetime.datetime):
            replay_requested_at = self.replay_requested_at.isoformat()
        else:
            replay_requested_at = self.replay_requested_at

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        attempt_list: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.attempt_list, Unset):
            attempt_list = []
            for attempt_list_item_data in self.attempt_list:
                attempt_list_item = attempt_list_item_data.to_dict()
                attempt_list.append(attempt_list_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "object": object_,
                "connection_id": connection_id,
                "external_id": external_id,
                "direction": direction,
                "template": template,
                "document_type": document_type,
                "document_number": document_number,
                "partner": partner,
                "request_id": request_id,
                "correlation_id": correlation_id,
                "trade_id": trade_id,
                "event_id": event_id,
                "sha256": sha256,
                "size_bytes": size_bytes,
                "state": state,
                "attempts": attempts,
                "dropped_fields": dropped_fields,
                "last_error": last_error,
                "exception_id": exception_id,
                "replay_reason": replay_reason,
                "replay_requested_by": replay_requested_by,
                "replay_requested_at": replay_requested_at,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )
        if attempt_list is not UNSET:
            field_dict["attempt_list"] = attempt_list

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.integration_message_attempt import (
            IntegrationMessageAttempt,
        )

        d = dict(src_dict)
        id = d.pop("id")

        object_ = cast(Literal["integration_message"], d.pop("object"))
        if object_ != "integration_message":
            raise ValueError(
                f"object must match const 'integration_message', got '{object_}'"
            )

        connection_id = d.pop("connection_id")

        external_id = d.pop("external_id")

        direction = check_integration_message_direction(d.pop("direction"))

        def _parse_template(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        template = _parse_template(d.pop("template"))

        def _parse_document_type(
            data: object,
        ) -> (
            IntegrationMessageDocumentTypeType1
            | IntegrationMessageDocumentTypeType2Type1
            | IntegrationMessageDocumentTypeType3Type1
            | None
        ):
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                document_type_type_1 = check_integration_message_document_type_type_1(
                    data
                )

                return document_type_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                document_type_type_2_type_1 = (
                    check_integration_message_document_type_type_2_type_1(data)
                )

                return document_type_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                document_type_type_3_type_1 = (
                    check_integration_message_document_type_type_3_type_1(data)
                )

                return document_type_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                IntegrationMessageDocumentTypeType1
                | IntegrationMessageDocumentTypeType2Type1
                | IntegrationMessageDocumentTypeType3Type1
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

        def _parse_request_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        request_id = _parse_request_id(d.pop("request_id"))

        def _parse_correlation_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        correlation_id = _parse_correlation_id(d.pop("correlation_id"))

        def _parse_trade_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        trade_id = _parse_trade_id(d.pop("trade_id"))

        def _parse_event_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        event_id = _parse_event_id(d.pop("event_id"))

        sha256 = d.pop("sha256")

        def _parse_size_bytes(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        size_bytes = _parse_size_bytes(d.pop("size_bytes"))

        state = check_integration_message_state(d.pop("state"))

        attempts = d.pop("attempts")

        dropped_fields = cast(list[str], d.pop("dropped_fields"))

        def _parse_last_error(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        last_error = _parse_last_error(d.pop("last_error"))

        def _parse_exception_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        exception_id = _parse_exception_id(d.pop("exception_id"))

        def _parse_replay_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        replay_reason = _parse_replay_reason(d.pop("replay_reason"))

        def _parse_replay_requested_by(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        replay_requested_by = _parse_replay_requested_by(d.pop("replay_requested_by"))

        def _parse_replay_requested_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                replay_requested_at_type_0 = datetime.datetime.fromisoformat(data)

                return replay_requested_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        replay_requested_at = _parse_replay_requested_at(d.pop("replay_requested_at"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        _attempt_list = d.pop("attempt_list", UNSET)
        attempt_list: list[IntegrationMessageAttempt] | Unset = UNSET
        if _attempt_list is not UNSET:
            attempt_list = []
            for attempt_list_item_data in _attempt_list:
                attempt_list_item = IntegrationMessageAttempt.from_dict(
                    attempt_list_item_data
                )

                attempt_list.append(attempt_list_item)

        integration_message = cls(
            id=id,
            object_=object_,
            connection_id=connection_id,
            external_id=external_id,
            direction=direction,
            template=template,
            document_type=document_type,
            document_number=document_number,
            partner=partner,
            request_id=request_id,
            correlation_id=correlation_id,
            trade_id=trade_id,
            event_id=event_id,
            sha256=sha256,
            size_bytes=size_bytes,
            state=state,
            attempts=attempts,
            dropped_fields=dropped_fields,
            last_error=last_error,
            exception_id=exception_id,
            replay_reason=replay_reason,
            replay_requested_by=replay_requested_by,
            replay_requested_at=replay_requested_at,
            created_at=created_at,
            updated_at=updated_at,
            attempt_list=attempt_list,
        )

        integration_message.additional_properties = d
        return integration_message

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
