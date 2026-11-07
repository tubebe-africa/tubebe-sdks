# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.integration_exception_resolve_outcome import (
    IntegrationExceptionResolveOutcome,
    check_integration_exception_resolve_outcome,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="IntegrationExceptionResolve")


@_attrs_define
class IntegrationExceptionResolve:
    resolution: str
    """ What was found and done. """
    outcome: IntegrationExceptionResolveOutcome | Unset = UNSET
    """ resolved (the default) or ignored (nothing to do; say why in resolution). """

    def to_dict(self) -> dict[str, Any]:
        resolution = self.resolution

        outcome: str | Unset = UNSET
        if not isinstance(self.outcome, Unset):
            outcome = self.outcome

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "resolution": resolution,
            }
        )
        if outcome is not UNSET:
            field_dict["outcome"] = outcome

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        resolution = d.pop("resolution")

        _outcome = d.pop("outcome", UNSET)
        outcome: IntegrationExceptionResolveOutcome | Unset
        if isinstance(_outcome, Unset):
            outcome = UNSET
        else:
            outcome = check_integration_exception_resolve_outcome(_outcome)

        integration_exception_resolve = cls(
            resolution=resolution,
            outcome=outcome,
        )

        return integration_exception_resolve
