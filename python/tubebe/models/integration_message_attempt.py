# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.integration_message_attempt_outcome import (
    IntegrationMessageAttemptOutcome,
    check_integration_message_attempt_outcome,
)

if TYPE_CHECKING:
    from ..models.integration_message_attempt_problem_type_0 import (
        IntegrationMessageAttemptProblemType0,
    )


T = TypeVar("T", bound="IntegrationMessageAttempt")


@_attrs_define
class IntegrationMessageAttempt:
    """One attempt at one back end (an event sent to several back ends has one attempt per back end)."""

    number: int
    backend: str
    """ What the attempt reached: the external system's endpoint or the Tubebe operation. """
    adapter: None | str
    """ The adapter and its version, for example erpnext@1.0.0. """
    template: None | str
    request_id: None | str
    started_at: datetime.datetime
    latency_ms: int
    outcome: IntegrationMessageAttemptOutcome
    problem: IntegrationMessageAttemptProblemType0 | None
    recorded_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.integration_message_attempt_problem_type_0 import (
            IntegrationMessageAttemptProblemType0,
        )

        number = self.number

        backend = self.backend

        adapter: None | str
        adapter = self.adapter

        template: None | str
        template = self.template

        request_id: None | str
        request_id = self.request_id

        started_at = self.started_at.isoformat()

        latency_ms = self.latency_ms

        outcome: str = self.outcome

        problem: dict[str, Any] | None
        if isinstance(self.problem, IntegrationMessageAttemptProblemType0):
            problem = self.problem.to_dict()
        else:
            problem = self.problem

        recorded_at = self.recorded_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "number": number,
                "backend": backend,
                "adapter": adapter,
                "template": template,
                "request_id": request_id,
                "started_at": started_at,
                "latency_ms": latency_ms,
                "outcome": outcome,
                "problem": problem,
                "recorded_at": recorded_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.integration_message_attempt_problem_type_0 import (
            IntegrationMessageAttemptProblemType0,
        )

        d = dict(src_dict)
        number = d.pop("number")

        backend = d.pop("backend")

        def _parse_adapter(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        adapter = _parse_adapter(d.pop("adapter"))

        def _parse_template(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        template = _parse_template(d.pop("template"))

        def _parse_request_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        request_id = _parse_request_id(d.pop("request_id"))

        started_at = datetime.datetime.fromisoformat(d.pop("started_at"))

        latency_ms = d.pop("latency_ms")

        outcome = check_integration_message_attempt_outcome(d.pop("outcome"))

        def _parse_problem(
            data: object,
        ) -> IntegrationMessageAttemptProblemType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                problem_type_0 = IntegrationMessageAttemptProblemType0.from_dict(data)

                return problem_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(IntegrationMessageAttemptProblemType0 | None, data)

        problem = _parse_problem(d.pop("problem"))

        recorded_at = datetime.datetime.fromisoformat(d.pop("recorded_at"))

        integration_message_attempt = cls(
            number=number,
            backend=backend,
            adapter=adapter,
            template=template,
            request_id=request_id,
            started_at=started_at,
            latency_ms=latency_ms,
            outcome=outcome,
            problem=problem,
            recorded_at=recorded_at,
        )

        integration_message_attempt.additional_properties = d
        return integration_message_attempt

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
