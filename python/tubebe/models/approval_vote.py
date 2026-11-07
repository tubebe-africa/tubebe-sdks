# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.approval_principal import ApprovalPrincipal


T = TypeVar("T", bound="ApprovalVote")


@_attrs_define
class ApprovalVote:
    """One approver's approval of a request (each distinct principal counts once towards the quorum)."""

    decided_by: ApprovalPrincipal
    """ Who acted: the OAuth client and the token subject. At Entry every caller is an API client of the
    organisation (a machine identity); human users arrive with Tubebe ID roles (Stage 11). """
    decided_at: datetime.datetime
    reason: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        decided_by = self.decided_by.to_dict()

        decided_at = self.decided_at.isoformat()

        reason: None | str | Unset
        if isinstance(self.reason, Unset):
            reason = UNSET
        else:
            reason = self.reason

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "decided_by": decided_by,
                "decided_at": decided_at,
            }
        )
        if reason is not UNSET:
            field_dict["reason"] = reason

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.approval_principal import ApprovalPrincipal

        d = dict(src_dict)
        decided_by = ApprovalPrincipal.from_dict(d.pop("decided_by"))

        decided_at = datetime.datetime.fromisoformat(d.pop("decided_at"))

        def _parse_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reason = _parse_reason(d.pop("reason", UNSET))

        approval_vote = cls(
            decided_by=decided_by,
            decided_at=decided_at,
            reason=reason,
        )

        approval_vote.additional_properties = d
        return approval_vote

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
