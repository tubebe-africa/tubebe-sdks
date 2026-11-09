# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.integration_message_attempt_create_problem_source import (
    IntegrationMessageAttemptCreateProblemSource,
    check_integration_message_attempt_create_problem_source,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="IntegrationMessageAttemptCreateProblem")


@_attrs_define
class IntegrationMessageAttemptCreateProblem:
    code: str
    source: IntegrationMessageAttemptCreateProblemSource
    source_code: str | Unset = UNSET
    detail: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        code = self.code

        source: str = self.source

        source_code = self.source_code

        detail = self.detail

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "code": code,
                "source": source,
            }
        )
        if source_code is not UNSET:
            field_dict["source_code"] = source_code
        if detail is not UNSET:
            field_dict["detail"] = detail

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        code = d.pop("code")

        source = check_integration_message_attempt_create_problem_source(
            d.pop("source")
        )

        source_code = d.pop("source_code", UNSET)

        detail = d.pop("detail", UNSET)

        integration_message_attempt_create_problem = cls(
            code=code,
            source=source,
            source_code=source_code,
            detail=detail,
        )

        return integration_message_attempt_create_problem
