# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

if TYPE_CHECKING:
    from ..models.project_brief_send_consent import ProjectBriefSendConsent


T = TypeVar("T", bound="ProjectBriefSend")


@_attrs_define
class ProjectBriefSend:
    consent: ProjectBriefSendConsent

    def to_dict(self) -> dict[str, Any]:
        consent = self.consent.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "consent": consent,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.project_brief_send_consent import (
            ProjectBriefSendConsent,
        )

        d = dict(src_dict)
        consent = ProjectBriefSendConsent.from_dict(d.pop("consent"))

        project_brief_send = cls(
            consent=consent,
        )

        return project_brief_send
