# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.integration_message_attempt_problem_type_0_source import (
    IntegrationMessageAttemptProblemType0Source,
    check_integration_message_attempt_problem_type_0_source,
)

T = TypeVar("T", bound="IntegrationMessageAttemptProblemType0")


@_attrs_define
class IntegrationMessageAttemptProblemType0:
    code: str
    source: IntegrationMessageAttemptProblemType0Source
    """ Whose fault it was. """
    source_code: None | str
    detail: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        code = self.code

        source: str = self.source

        source_code: None | str
        source_code = self.source_code

        detail: None | str
        detail = self.detail

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "code": code,
                "source": source,
                "source_code": source_code,
                "detail": detail,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        code = d.pop("code")

        source = check_integration_message_attempt_problem_type_0_source(
            d.pop("source")
        )

        def _parse_source_code(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        source_code = _parse_source_code(d.pop("source_code"))

        def _parse_detail(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        detail = _parse_detail(d.pop("detail"))

        integration_message_attempt_problem_type_0 = cls(
            code=code,
            source=source,
            source_code=source_code,
            detail=detail,
        )

        integration_message_attempt_problem_type_0.additional_properties = d
        return integration_message_attempt_problem_type_0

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
