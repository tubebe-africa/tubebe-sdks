# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.approval_reason_code import ApprovalReasonCode, check_approval_reason_code
from ..types import UNSET, Unset

T = TypeVar("T", bound="ApprovalReject")


@_attrs_define
class ApprovalReject:
    reason_code: ApprovalReasonCode
    """ Why an approver rejected a request (AI-4.6). """
    reason: str | Unset = UNSET
    """ Required when reason_code is other. """

    def to_dict(self) -> dict[str, Any]:
        reason_code: str = self.reason_code

        reason = self.reason

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "reason_code": reason_code,
            }
        )
        if reason is not UNSET:
            field_dict["reason"] = reason

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        reason_code = check_approval_reason_code(d.pop("reason_code"))

        reason = d.pop("reason", UNSET)

        approval_reject = cls(
            reason_code=reason_code,
            reason=reason,
        )

        return approval_reject
