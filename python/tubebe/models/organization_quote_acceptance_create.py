# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

T = TypeVar("T", bound="OrganizationQuoteAcceptanceCreate")


@_attrs_define
class OrganizationQuoteAcceptanceCreate:
    terms_version: str
    """ The terms_version GET /quotes/{quote_id} shows (422 not_current otherwise). """

    def to_dict(self) -> dict[str, Any]:
        terms_version = self.terms_version

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "terms_version": terms_version,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        terms_version = d.pop("terms_version")

        organization_quote_acceptance_create = cls(
            terms_version=terms_version,
        )

        return organization_quote_acceptance_create
