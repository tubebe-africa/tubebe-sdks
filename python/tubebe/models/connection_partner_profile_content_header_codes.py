# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

if TYPE_CHECKING:
    from ..models.connection_partner_profile_content_header_codes_additional_property import (
        ConnectionPartnerProfileContentHeaderCodesAdditionalProperty,
    )


T = TypeVar("T", bound="ConnectionPartnerProfileContentHeaderCodes")


@_attrs_define
class ConnectionPartnerProfileContentHeaderCodes:
    """The header code variants the partner's guide requires: code list name to Tubebe's value to the partner's."""

    additional_properties: dict[
        str, ConnectionPartnerProfileContentHeaderCodesAdditionalProperty
    ] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:

        field_dict: dict[str, Any] = {}
        for prop_name, prop in self.additional_properties.items():
            field_dict[prop_name] = prop.to_dict()

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.connection_partner_profile_content_header_codes_additional_property import (
            ConnectionPartnerProfileContentHeaderCodesAdditionalProperty,
        )

        d = dict(src_dict)
        connection_partner_profile_content_header_codes = cls()

        additional_properties = {}
        for prop_name, prop_dict in d.items():
            additional_property = (
                ConnectionPartnerProfileContentHeaderCodesAdditionalProperty.from_dict(
                    prop_dict
                )
            )

            additional_properties[prop_name] = additional_property

        connection_partner_profile_content_header_codes.additional_properties = (
            additional_properties
        )
        return connection_partner_profile_content_header_codes

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(
        self, key: str
    ) -> ConnectionPartnerProfileContentHeaderCodesAdditionalProperty:
        return self.additional_properties[key]

    def __setitem__(
        self,
        key: str,
        value: ConnectionPartnerProfileContentHeaderCodesAdditionalProperty,
    ) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
