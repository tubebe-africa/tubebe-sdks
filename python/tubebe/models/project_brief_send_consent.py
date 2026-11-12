# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

T = TypeVar("T", bound="ProjectBriefSendConsent")


@_attrs_define
class ProjectBriefSendConsent:
    agreed: bool
    statement_sha256: str
    """ The SHA-256 of the consent.statement of the brief you were shown. """

    def to_dict(self) -> dict[str, Any]:
        agreed = self.agreed

        statement_sha256 = self.statement_sha256

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "agreed": agreed,
                "statement_sha256": statement_sha256,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        agreed = d.pop("agreed")

        statement_sha256 = d.pop("statement_sha256")

        project_brief_send_consent = cls(
            agreed=agreed,
            statement_sha256=statement_sha256,
        )

        return project_brief_send_consent
