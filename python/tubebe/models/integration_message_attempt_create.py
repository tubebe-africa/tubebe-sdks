# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.integration_message_attempt_create_outcome import (
    IntegrationMessageAttemptCreateOutcome,
    check_integration_message_attempt_create_outcome,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.integration_message_attempt_create_problem import (
        IntegrationMessageAttemptCreateProblem,
    )


T = TypeVar("T", bound="IntegrationMessageAttemptCreate")


@_attrs_define
class IntegrationMessageAttemptCreate:
    """A failed or retrying attempt names its problem (required_unless_succeeded). final: true on a failed attempt dead-
    letters the message and raises the integration exception connector_unavailable, once.

    """

    backend: str
    started_at: datetime.datetime
    latency_ms: int
    outcome: IntegrationMessageAttemptCreateOutcome
    adapter: str | Unset = UNSET
    template: str | Unset = UNSET
    request_id: str | Unset = UNSET
    final: bool | Unset = UNSET
    """ The connector gives up: the message is dead-lettered. """
    problem: IntegrationMessageAttemptCreateProblem | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        backend = self.backend

        started_at = self.started_at.isoformat()

        latency_ms = self.latency_ms

        outcome: str = self.outcome

        adapter = self.adapter

        template = self.template

        request_id = self.request_id

        final = self.final

        problem: dict[str, Any] | Unset = UNSET
        if not isinstance(self.problem, Unset):
            problem = self.problem.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "backend": backend,
                "started_at": started_at,
                "latency_ms": latency_ms,
                "outcome": outcome,
            }
        )
        if adapter is not UNSET:
            field_dict["adapter"] = adapter
        if template is not UNSET:
            field_dict["template"] = template
        if request_id is not UNSET:
            field_dict["request_id"] = request_id
        if final is not UNSET:
            field_dict["final"] = final
        if problem is not UNSET:
            field_dict["problem"] = problem

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.integration_message_attempt_create_problem import (
            IntegrationMessageAttemptCreateProblem,
        )

        d = dict(src_dict)
        backend = d.pop("backend")

        started_at = datetime.datetime.fromisoformat(d.pop("started_at"))

        latency_ms = d.pop("latency_ms")

        outcome = check_integration_message_attempt_create_outcome(d.pop("outcome"))

        adapter = d.pop("adapter", UNSET)

        template = d.pop("template", UNSET)

        request_id = d.pop("request_id", UNSET)

        final = d.pop("final", UNSET)

        _problem = d.pop("problem", UNSET)
        problem: IntegrationMessageAttemptCreateProblem | Unset
        if isinstance(_problem, Unset):
            problem = UNSET
        else:
            problem = IntegrationMessageAttemptCreateProblem.from_dict(_problem)

        integration_message_attempt_create = cls(
            backend=backend,
            started_at=started_at,
            latency_ms=latency_ms,
            outcome=outcome,
            adapter=adapter,
            template=template,
            request_id=request_id,
            final=final,
            problem=problem,
        )

        return integration_message_attempt_create
