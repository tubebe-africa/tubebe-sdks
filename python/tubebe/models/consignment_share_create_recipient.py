# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="ConsignmentShareCreateRecipient")


@_attrs_define
class ConsignmentShareCreateRecipient:
    """A registered buyer (organization_id), or a link (name and country)."""

    organization_id: str | Unset = UNSET
    name: str | Unset = UNSET
    country: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        organization_id = self.organization_id

        name = self.name

        country = self.country

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if organization_id is not UNSET:
            field_dict["organization_id"] = organization_id
        if name is not UNSET:
            field_dict["name"] = name
        if country is not UNSET:
            field_dict["country"] = country

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        organization_id = d.pop("organization_id", UNSET)

        name = d.pop("name", UNSET)

        country = d.pop("country", UNSET)

        consignment_share_create_recipient = cls(
            organization_id=organization_id,
            name=name,
            country=country,
        )

        return consignment_share_create_recipient
