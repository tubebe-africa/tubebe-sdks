# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.rfi_number_question_kind import (
    RfiNumberQuestionKind,
    check_rfi_number_question_kind,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="RfiNumberQuestion")


@_attrs_define
class RfiNumberQuestion:
    """Asked for a typical month and the busiest month."""

    field: str
    question: str
    unit: str
    """ For example "orders a month", "sites", "KES a month". """
    kind: RfiNumberQuestionKind
    """ count: a whole number (numbers); money: a Money in currency (amounts). """
    join_step3_measure: bool
    """ The Join form asked this as a band: see prefill. """
    currency: str | Unset = UNSET
    """ money only (KES). """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        field = self.field

        question = self.question

        unit = self.unit

        kind: str = self.kind

        join_step3_measure = self.join_step3_measure

        currency = self.currency

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "field": field,
                "question": question,
                "unit": unit,
                "kind": kind,
                "join_step3_measure": join_step3_measure,
            }
        )
        if currency is not UNSET:
            field_dict["currency"] = currency

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        field = d.pop("field")

        question = d.pop("question")

        unit = d.pop("unit")

        kind = check_rfi_number_question_kind(d.pop("kind"))

        join_step3_measure = d.pop("join_step3_measure")

        currency = d.pop("currency", UNSET)

        rfi_number_question = cls(
            field=field,
            question=question,
            unit=unit,
            kind=kind,
            join_step3_measure=join_step3_measure,
            currency=currency,
        )

        rfi_number_question.additional_properties = d
        return rfi_number_question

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
