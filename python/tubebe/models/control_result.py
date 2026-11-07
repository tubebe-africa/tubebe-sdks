# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.control_result_result import (
    ControlResultResult,
    check_control_result_result,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.control_result_observed import ControlResultObserved


T = TypeVar("T", bound="ControlResult")


@_attrs_define
class ControlResult:
    control: str
    result: ControlResultResult
    observed: ControlResultObserved
    """ What was measured (the DS-113 controls are judged from these values against the run's thresholds). """
    evidence: list[str]
    """ Request IDs, event IDs or evidence file IDs. """
    note: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        control = self.control

        result: str = self.result

        observed = self.observed.to_dict()

        evidence = self.evidence

        note = self.note

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "control": control,
                "result": result,
                "observed": observed,
                "evidence": evidence,
            }
        )
        if note is not UNSET:
            field_dict["note"] = note

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.control_result_observed import (
            ControlResultObserved,
        )

        d = dict(src_dict)
        control = d.pop("control")

        result = check_control_result_result(d.pop("result"))

        observed = ControlResultObserved.from_dict(d.pop("observed"))

        evidence = cast(list[str], d.pop("evidence"))

        note = d.pop("note", UNSET)

        control_result = cls(
            control=control,
            result=result,
            observed=observed,
            evidence=evidence,
            note=note,
        )

        return control_result
