# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="WebhookAttempt")


@_attrs_define
class WebhookAttempt:
    attempt: int
    attempted_at: datetime.datetime
    status_code: int | None | Unset = UNSET
    """ HTTP status the receiver answered; null when there was no response. """
    error: None | str | Unset = UNSET
    """ timeout, connection_failed, blocked_destination, secret_unavailable, or http_<status text>. """
    duration_ms: int | None | Unset = UNSET
    """ Latency: from sending the request to the end of the answer (or the failure). """
    url: None | str | Unset = UNSET
    """ The URL the request went to (the endpoint URL at the time of the attempt). """
    request_body_bytes: int | None | Unset = UNSET
    """ Size of the CloudEvent body sent. """
    signed_at: datetime.datetime | None | Unset = UNSET
    """ The `t` of the Tubebe-Signature header, as a time, to check your timestamp tolerance against. """
    v1_count: int | None | Unset = UNSET
    """ How many `v1` values the Tubebe-Signature header carried (2 for up to 24 hours after a secret rotation). """
    response_body: None | str | Unset = UNSET
    """ The start of the receiver's answer (at most 2,048 bytes, invalid UTF-8 removed), as the receiver sent it:
    untrusted third-party text. Recorded only where response capture is on (the sandbox; off in production), and
    cleared after the retention period (7 days by default). Never returned to an AI agent credential. """
    response_body_truncated: bool | None | Unset = UNSET
    """ The answer was longer than what was recorded. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        attempt = self.attempt

        attempted_at = self.attempted_at.isoformat()

        status_code: int | None | Unset
        if isinstance(self.status_code, Unset):
            status_code = UNSET
        else:
            status_code = self.status_code

        error: None | str | Unset
        if isinstance(self.error, Unset):
            error = UNSET
        else:
            error = self.error

        duration_ms: int | None | Unset
        if isinstance(self.duration_ms, Unset):
            duration_ms = UNSET
        else:
            duration_ms = self.duration_ms

        url: None | str | Unset
        if isinstance(self.url, Unset):
            url = UNSET
        else:
            url = self.url

        request_body_bytes: int | None | Unset
        if isinstance(self.request_body_bytes, Unset):
            request_body_bytes = UNSET
        else:
            request_body_bytes = self.request_body_bytes

        signed_at: None | str | Unset
        if isinstance(self.signed_at, Unset):
            signed_at = UNSET
        elif isinstance(self.signed_at, datetime.datetime):
            signed_at = self.signed_at.isoformat()
        else:
            signed_at = self.signed_at

        v1_count: int | None | Unset
        if isinstance(self.v1_count, Unset):
            v1_count = UNSET
        else:
            v1_count = self.v1_count

        response_body: None | str | Unset
        if isinstance(self.response_body, Unset):
            response_body = UNSET
        else:
            response_body = self.response_body

        response_body_truncated: bool | None | Unset
        if isinstance(self.response_body_truncated, Unset):
            response_body_truncated = UNSET
        else:
            response_body_truncated = self.response_body_truncated

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "attempt": attempt,
                "attempted_at": attempted_at,
            }
        )
        if status_code is not UNSET:
            field_dict["status_code"] = status_code
        if error is not UNSET:
            field_dict["error"] = error
        if duration_ms is not UNSET:
            field_dict["duration_ms"] = duration_ms
        if url is not UNSET:
            field_dict["url"] = url
        if request_body_bytes is not UNSET:
            field_dict["request_body_bytes"] = request_body_bytes
        if signed_at is not UNSET:
            field_dict["signed_at"] = signed_at
        if v1_count is not UNSET:
            field_dict["v1_count"] = v1_count
        if response_body is not UNSET:
            field_dict["response_body"] = response_body
        if response_body_truncated is not UNSET:
            field_dict["response_body_truncated"] = response_body_truncated

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        attempt = d.pop("attempt")

        attempted_at = datetime.datetime.fromisoformat(d.pop("attempted_at"))

        def _parse_status_code(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        status_code = _parse_status_code(d.pop("status_code", UNSET))

        def _parse_error(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        error = _parse_error(d.pop("error", UNSET))

        def _parse_duration_ms(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        duration_ms = _parse_duration_ms(d.pop("duration_ms", UNSET))

        def _parse_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        url = _parse_url(d.pop("url", UNSET))

        def _parse_request_body_bytes(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        request_body_bytes = _parse_request_body_bytes(
            d.pop("request_body_bytes", UNSET)
        )

        def _parse_signed_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                signed_at_type_0 = datetime.datetime.fromisoformat(data)

                return signed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        signed_at = _parse_signed_at(d.pop("signed_at", UNSET))

        def _parse_v1_count(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        v1_count = _parse_v1_count(d.pop("v1_count", UNSET))

        def _parse_response_body(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        response_body = _parse_response_body(d.pop("response_body", UNSET))

        def _parse_response_body_truncated(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        response_body_truncated = _parse_response_body_truncated(
            d.pop("response_body_truncated", UNSET)
        )

        webhook_attempt = cls(
            attempt=attempt,
            attempted_at=attempted_at,
            status_code=status_code,
            error=error,
            duration_ms=duration_ms,
            url=url,
            request_body_bytes=request_body_bytes,
            signed_at=signed_at,
            v1_count=v1_count,
            response_body=response_body,
            response_body_truncated=response_body_truncated,
        )

        webhook_attempt.additional_properties = d
        return webhook_attempt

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
