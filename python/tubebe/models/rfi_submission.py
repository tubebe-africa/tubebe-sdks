# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import (
    Any,
    Literal,
    TypeVar,
    cast,
)

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.rfi_status import RfiStatus, check_rfi_status

T = TypeVar("T", bound="RfiSubmission")


@_attrs_define
class RfiSubmission:
    object_: Literal["rfi_submission"]
    rfi_id: str
    submission_id: str
    """ rfs_: the submission's stable ID. """
    status: RfiStatus
    """ sent, opened (the link was opened), in_progress (an answer saved), submitted, then the quote's steps:
    quoted, quote_sent, accepted, declined. expired: the deadline passed before submission (Tubebe can send the link
    again); revoked: Tubebe withdrew it. draft is reserved (not used today). """
    submitted_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_

        rfi_id = self.rfi_id

        submission_id = self.submission_id

        status: str = self.status

        submitted_at = self.submitted_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "rfi_id": rfi_id,
                "submission_id": submission_id,
                "status": status,
                "submitted_at": submitted_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        object_ = cast(Literal["rfi_submission"], d.pop("object"))
        if object_ != "rfi_submission":
            raise ValueError(
                f"object must match const 'rfi_submission', got '{object_}'"
            )

        rfi_id = d.pop("rfi_id")

        submission_id = d.pop("submission_id")

        status = check_rfi_status(d.pop("status"))

        submitted_at = datetime.datetime.fromisoformat(d.pop("submitted_at"))

        rfi_submission = cls(
            object_=object_,
            rfi_id=rfi_id,
            submission_id=submission_id,
            status=status,
            submitted_at=submitted_at,
        )

        rfi_submission.additional_properties = d
        return rfi_submission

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
