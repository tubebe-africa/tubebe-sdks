# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import (
    TYPE_CHECKING,
    Any,
    Literal,
    TypeVar,
    cast,
)

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.rfi_status import RfiStatus, check_rfi_status

if TYPE_CHECKING:
    from ..models.rfi_answers import RfiAnswers


T = TypeVar("T", bound="RfiDraft")


@_attrs_define
class RfiDraft:
    object_: Literal["rfi_draft"]
    rfi_id: str
    status: RfiStatus
    """ sent, opened (the link was opened), in_progress (an answer saved), submitted, then the quote's steps:
    quoted, quote_sent, accepted, declined. expired: the deadline passed before submission (Tubebe can send the link
    again); revoked: Tubebe withdrew it. draft is reserved (not used today). """
    revision: int
    saved_at: datetime.datetime
    answers: RfiAnswers
    """ The answers, in the RFI spec's field names. In a PATCH, null removes what it names. """
    missing: list[str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_

        rfi_id = self.rfi_id

        status: str = self.status

        revision = self.revision

        saved_at = self.saved_at.isoformat()

        answers = self.answers.to_dict()

        missing = self.missing

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "rfi_id": rfi_id,
                "status": status,
                "revision": revision,
                "saved_at": saved_at,
                "answers": answers,
                "missing": missing,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.rfi_answers import RfiAnswers

        d = dict(src_dict)
        object_ = cast(Literal["rfi_draft"], d.pop("object"))
        if object_ != "rfi_draft":
            raise ValueError(f"object must match const 'rfi_draft', got '{object_}'")

        rfi_id = d.pop("rfi_id")

        status = check_rfi_status(d.pop("status"))

        revision = d.pop("revision")

        saved_at = datetime.datetime.fromisoformat(d.pop("saved_at"))

        answers = RfiAnswers.from_dict(d.pop("answers"))

        missing = cast(list[str], d.pop("missing"))

        rfi_draft = cls(
            object_=object_,
            rfi_id=rfi_id,
            status=status,
            revision=revision,
            saved_at=saved_at,
            answers=answers,
            missing=missing,
        )

        rfi_draft.additional_properties = d
        return rfi_draft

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
