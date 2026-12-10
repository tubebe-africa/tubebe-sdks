# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.batch_problem_report_create_reason import (
    BatchProblemReportCreateReason,
    check_batch_problem_report_create_reason,
)

T = TypeVar("T", bound="BatchProblemReportCreate")


@_attrs_define
class BatchProblemReportCreate:
    gtin: str
    """ GTIN-8, -12, -13 or -14 of the product. """
    batch: str
    reason: BatchProblemReportCreateReason
    note: str
    """ What you saw, for the brand owner. """

    def to_dict(self) -> dict[str, Any]:
        gtin = self.gtin

        batch = self.batch

        reason: str = self.reason

        note = self.note

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "gtin": gtin,
                "batch": batch,
                "reason": reason,
                "note": note,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        gtin = d.pop("gtin")

        batch = d.pop("batch")

        reason = check_batch_problem_report_create_reason(d.pop("reason"))

        note = d.pop("note")

        batch_problem_report_create = cls(
            gtin=gtin,
            batch=batch,
            reason=reason,
            note=note,
        )

        return batch_problem_report_create
