# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="ConnectionPartnerProfileContentSplitting")


@_attrs_define
class ConnectionPartnerProfileContentSplitting:
    one_document_per_order: bool | Unset = UNSET
    max_lines_per_document: int | Unset = UNSET
    """ 0 for no limit. """

    def to_dict(self) -> dict[str, Any]:
        one_document_per_order = self.one_document_per_order

        max_lines_per_document = self.max_lines_per_document

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if one_document_per_order is not UNSET:
            field_dict["one_document_per_order"] = one_document_per_order
        if max_lines_per_document is not UNSET:
            field_dict["max_lines_per_document"] = max_lines_per_document

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        one_document_per_order = d.pop("one_document_per_order", UNSET)

        max_lines_per_document = d.pop("max_lines_per_document", UNSET)

        connection_partner_profile_content_splitting = cls(
            one_document_per_order=one_document_per_order,
            max_lines_per_document=max_lines_per_document,
        )

        return connection_partner_profile_content_splitting
