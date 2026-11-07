# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.attempt_outcome import AttemptOutcome, check_attempt_outcome
from ..models.fiscal_route import FiscalRoute, check_fiscal_route
from ..models.route_mode import RouteMode, check_route_mode
from ..models.submission_attempt_kind import (
    SubmissionAttemptKind,
    check_submission_attempt_kind,
)

T = TypeVar("T", bound="SubmissionAttempt")


@_attrs_define
class SubmissionAttempt:
    """One call to the route. Recorded before the request; never a payload or a credential here."""

    attempt_number: int
    kind: SubmissionAttemptKind
    """ Only an accepted submit can lead to a charge, once per document; lookups never. """
    route: FiscalRoute
    """ How the document reaches KRA. Never affects charges. `vscu` is reserved. """
    mode: RouteMode
    """ `simulated`: answered by Tubebe's simulated route (sandbox); its fiscal data is synthetic. """
    outcome: AttemptOutcome | None
    """ Null while in flight. """
    outcome_reason: None | str
    """ A code, for example timeout or overlapped_data. """
    result_code: None | str
    """ The route's code verbatim. """
    request_sha256: str
    """ Identity of the request (a resend after reconciliation has the same). """
    response_sha256: None | str
    sent_at: datetime.datetime
    completed_at: datetime.datetime | None
    latency_ms: int | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        attempt_number = self.attempt_number

        kind: str = self.kind

        route: str = self.route

        mode: str = self.mode

        outcome: None | str
        if isinstance(self.outcome, str):
            outcome = self.outcome
        else:
            outcome = self.outcome

        outcome_reason: None | str
        outcome_reason = self.outcome_reason

        result_code: None | str
        result_code = self.result_code

        request_sha256 = self.request_sha256

        response_sha256: None | str
        response_sha256 = self.response_sha256

        sent_at = self.sent_at.isoformat()

        completed_at: None | str
        if isinstance(self.completed_at, datetime.datetime):
            completed_at = self.completed_at.isoformat()
        else:
            completed_at = self.completed_at

        latency_ms: int | None
        latency_ms = self.latency_ms

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "attempt_number": attempt_number,
                "kind": kind,
                "route": route,
                "mode": mode,
                "outcome": outcome,
                "outcome_reason": outcome_reason,
                "result_code": result_code,
                "request_sha256": request_sha256,
                "response_sha256": response_sha256,
                "sent_at": sent_at,
                "completed_at": completed_at,
                "latency_ms": latency_ms,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        attempt_number = d.pop("attempt_number")

        kind = check_submission_attempt_kind(d.pop("kind"))

        route = check_fiscal_route(d.pop("route"))

        mode = check_route_mode(d.pop("mode"))

        def _parse_outcome(data: object) -> AttemptOutcome | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                outcome_type_0 = check_attempt_outcome(data)

                return outcome_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AttemptOutcome | None, data)

        outcome = _parse_outcome(d.pop("outcome"))

        def _parse_outcome_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        outcome_reason = _parse_outcome_reason(d.pop("outcome_reason"))

        def _parse_result_code(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        result_code = _parse_result_code(d.pop("result_code"))

        request_sha256 = d.pop("request_sha256")

        def _parse_response_sha256(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        response_sha256 = _parse_response_sha256(d.pop("response_sha256"))

        sent_at = datetime.datetime.fromisoformat(d.pop("sent_at"))

        def _parse_completed_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                completed_at_type_0 = datetime.datetime.fromisoformat(data)

                return completed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        completed_at = _parse_completed_at(d.pop("completed_at"))

        def _parse_latency_ms(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        latency_ms = _parse_latency_ms(d.pop("latency_ms"))

        submission_attempt = cls(
            attempt_number=attempt_number,
            kind=kind,
            route=route,
            mode=mode,
            outcome=outcome,
            outcome_reason=outcome_reason,
            result_code=result_code,
            request_sha256=request_sha256,
            response_sha256=response_sha256,
            sent_at=sent_at,
            completed_at=completed_at,
            latency_ms=latency_ms,
        )

        submission_attempt.additional_properties = d
        return submission_attempt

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
