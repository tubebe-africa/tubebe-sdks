# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="QuoteAcceptanceCreate")


@_attrs_define
class QuoteAcceptanceCreate:
    terms_version: str
    """ The terms_version GET /quote shows (422 not_current otherwise). """
    token: str | Unset = UNSET
    """ The link's token, when not sent in the Authorization header. """

    def to_dict(self) -> dict[str, Any]:
        terms_version = self.terms_version

        token = self.token

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "terms_version": terms_version,
            }
        )
        if token is not UNSET:
            field_dict["token"] = token

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        terms_version = d.pop("terms_version")

        token = d.pop("token", UNSET)

        quote_acceptance_create = cls(
            terms_version=terms_version,
            token=token,
        )

        return quote_acceptance_create
