# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.connector_document_direction import (
    ConnectorDocumentDirection,
    check_connector_document_direction,
)
from ..models.connector_document_document import (
    ConnectorDocumentDocument,
    check_connector_document_document,
)
from ..models.connector_document_roles_item import (
    ConnectorDocumentRolesItem,
    check_connector_document_roles_item,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="ConnectorDocument")


@_attrs_define
class ConnectorDocument:
    document: ConnectorDocumentDocument
    """ Trade documents only: never a payment. Clients must tolerate new values. """
    direction: ConnectorDocumentDirection
    """ inbound: from the external system to Tubebe; outbound: from Tubebe to it. """
    template: str
    """ The mapping template and version it uses: <system>/<object>/<in|out>@<semver>. """
    triggers: list[str]
    """ The Tubebe events that send an outbound document. """
    roles: list[ConnectorDocumentRolesItem]
    """ Which side of the trade uses it. """
    description: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        document: str = self.document

        direction: str = self.direction

        template = self.template

        triggers = self.triggers

        roles = []
        for roles_item_data in self.roles:
            roles_item: str = roles_item_data
            roles.append(roles_item)

        description = self.description

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "document": document,
                "direction": direction,
                "template": template,
                "triggers": triggers,
                "roles": roles,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        document = check_connector_document_document(d.pop("document"))

        direction = check_connector_document_direction(d.pop("direction"))

        template = d.pop("template")

        triggers = cast(list[str], d.pop("triggers"))

        roles = []
        _roles = d.pop("roles")
        for roles_item_data in _roles:
            roles_item = check_connector_document_roles_item(roles_item_data)

            roles.append(roles_item)

        description = d.pop("description", UNSET)

        connector_document = cls(
            document=document,
            direction=direction,
            template=template,
            triggers=triggers,
            roles=roles,
            description=description,
        )

        connector_document.additional_properties = d
        return connector_document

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
