# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.grantee_kind import GranteeKind, check_grantee_kind
from ..types import UNSET, Unset

T = TypeVar("T", bound="NamedParty")


@_attrs_define
class NamedParty:
    """An organisation by its registered business name."""

    id: str
    name: str
    kind: GranteeKind | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        kind: str | Unset = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "name": name,
            }
        )
        if kind is not UNSET:
            field_dict["kind"] = kind

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        _kind = d.pop("kind", UNSET)
        kind: GranteeKind | Unset
        if isinstance(_kind, Unset):
            kind = UNSET
        else:
            kind = check_grantee_kind(_kind)

        named_party = cls(
            id=id,
            name=name,
            kind=kind,
        )

        return named_party
