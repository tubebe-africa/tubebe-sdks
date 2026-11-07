# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="IntegrationMessageRef")


@_attrs_define
class IntegrationMessageRef:
    """The connector's own stored message, by its ID and SHA-256 (lowercase hex). Never the content."""

    id: str | Unset = UNSET
    sha256: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        sha256 = self.sha256

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if sha256 is not UNSET:
            field_dict["sha256"] = sha256

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        sha256 = d.pop("sha256", UNSET)

        integration_message_ref = cls(
            id=id,
            sha256=sha256,
        )

        return integration_message_ref
