# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

T = TypeVar("T", bound="RevisionDecision")


@_attrs_define
class RevisionDecision:
    reason_code: str
    reason: str
    policy_version: str
    decided_at: datetime.datetime

    def to_dict(self) -> dict[str, Any]:
        reason_code = self.reason_code

        reason = self.reason

        policy_version = self.policy_version

        decided_at = self.decided_at.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "reason_code": reason_code,
                "reason": reason,
                "policy_version": policy_version,
                "decided_at": decided_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        reason_code = d.pop("reason_code")

        reason = d.pop("reason")

        policy_version = d.pop("policy_version")

        decided_at = datetime.datetime.fromisoformat(d.pop("decided_at"))

        revision_decision = cls(
            reason_code=reason_code,
            reason=reason,
            policy_version=policy_version,
            decided_at=decided_at,
        )

        return revision_decision
