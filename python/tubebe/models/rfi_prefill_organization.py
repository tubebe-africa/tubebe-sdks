# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="RfiPrefillOrganization")


@_attrs_define
class RfiPrefillOrganization:
    legal_name: str
    join_reference: str
    roles: list[str]
    """ All the roles the organisation gave at Join. """
    size_band: str | Unset = UNSET
    country: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        legal_name = self.legal_name

        join_reference = self.join_reference

        roles = self.roles

        size_band = self.size_band

        country = self.country

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "legal_name": legal_name,
                "join_reference": join_reference,
                "roles": roles,
            }
        )
        if size_band is not UNSET:
            field_dict["size_band"] = size_band
        if country is not UNSET:
            field_dict["country"] = country

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        legal_name = d.pop("legal_name")

        join_reference = d.pop("join_reference")

        roles = cast(list[str], d.pop("roles"))

        size_band = d.pop("size_band", UNSET)

        country = d.pop("country", UNSET)

        rfi_prefill_organization = cls(
            legal_name=legal_name,
            join_reference=join_reference,
            roles=roles,
            size_band=size_band,
            country=country,
        )

        rfi_prefill_organization.additional_properties = d
        return rfi_prefill_organization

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
