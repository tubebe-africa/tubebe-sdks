# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

T = TypeVar("T", bound="CertificationRunReadiness")


@_attrs_define
class CertificationRunReadiness:
    """Advisory only (ADR-P4 2.2); never stored on a listing, never public, never a threshold."""

    label: str
    score: int

    def to_dict(self) -> dict[str, Any]:
        label = self.label

        score = self.score

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "label": label,
                "score": score,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        label = d.pop("label")

        score = d.pop("score")

        certification_run_readiness = cls(
            label=label,
            score=score,
        )

        return certification_run_readiness
