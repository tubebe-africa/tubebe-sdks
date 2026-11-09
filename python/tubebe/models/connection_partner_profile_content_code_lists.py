# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

if TYPE_CHECKING:
    from ..models.connection_partner_profile_content_code_lists_additional_property import (
        ConnectionPartnerProfileContentCodeListsAdditionalProperty,
    )


T = TypeVar("T", bound="ConnectionPartnerProfileContentCodeLists")


@_attrs_define
class ConnectionPartnerProfileContentCodeLists:
    """Template ID (system/object/direction, every version) to code list to code to the partner's code. Only a template's
    overridable lists can be overridden: for a template of Tubebe's own library a list it does not have, or does not let
    a profile override, is refused (422).

    """

    additional_properties: dict[
        str, ConnectionPartnerProfileContentCodeListsAdditionalProperty
    ] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:

        field_dict: dict[str, Any] = {}
        for prop_name, prop in self.additional_properties.items():
            field_dict[prop_name] = prop.to_dict()

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.connection_partner_profile_content_code_lists_additional_property import (
            ConnectionPartnerProfileContentCodeListsAdditionalProperty,
        )

        d = dict(src_dict)
        connection_partner_profile_content_code_lists = cls()

        additional_properties = {}
        for prop_name, prop_dict in d.items():
            additional_property = (
                ConnectionPartnerProfileContentCodeListsAdditionalProperty.from_dict(
                    prop_dict
                )
            )

            additional_properties[prop_name] = additional_property

        connection_partner_profile_content_code_lists.additional_properties = (
            additional_properties
        )
        return connection_partner_profile_content_code_lists

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(
        self, key: str
    ) -> ConnectionPartnerProfileContentCodeListsAdditionalProperty:
        return self.additional_properties[key]

    def __setitem__(
        self,
        key: str,
        value: ConnectionPartnerProfileContentCodeListsAdditionalProperty,
    ) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
