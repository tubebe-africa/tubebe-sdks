# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.rfi_answers import RfiAnswers


T = TypeVar("T", bound="RfiAnswersSave")


@_attrs_define
class RfiAnswersSave:
    answers: RfiAnswers
    """ The answers, in the RFI spec's field names. In a PATCH, null removes what it names. """
    revision: int | Unset = UNSET
    """ The revision the form read (412 rfi stale when the answers changed since). """
    token: str | Unset = UNSET
    """ The link's token, when not sent in the Authorization header. """

    def to_dict(self) -> dict[str, Any]:
        answers = self.answers.to_dict()

        revision = self.revision

        token = self.token

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "answers": answers,
            }
        )
        if revision is not UNSET:
            field_dict["revision"] = revision
        if token is not UNSET:
            field_dict["token"] = token

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.rfi_answers import RfiAnswers

        d = dict(src_dict)
        answers = RfiAnswers.from_dict(d.pop("answers"))

        revision = d.pop("revision", UNSET)

        token = d.pop("token", UNSET)

        rfi_answers_save = cls(
            answers=answers,
            revision=revision,
            token=token,
        )

        return rfi_answers_save
