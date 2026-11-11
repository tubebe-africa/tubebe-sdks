# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.connection_capabilities_declared_type_0_features import (
        ConnectionCapabilitiesDeclaredType0Features,
    )
    from ..models.connection_capabilities_declared_type_0_limits import (
        ConnectionCapabilitiesDeclaredType0Limits,
    )
    from ..models.connection_capabilities_declared_type_0_refused_item import (
        ConnectionCapabilitiesDeclaredType0RefusedItem,
    )
    from ..models.connector_document import ConnectorDocument
    from ..models.connector_readiness import ConnectorReadiness
    from ..models.connector_support import ConnectorSupport


T = TypeVar("T", bound="ConnectionCapabilitiesDeclaredType0")


@_attrs_define
class ConnectionCapabilitiesDeclaredType0:
    format_: str
    connector: str
    version: str
    documents: list[ConnectorDocument]
    features: ConnectionCapabilitiesDeclaredType0Features
    refused: list[ConnectionCapabilitiesDeclaredType0RefusedItem]
    limits: ConnectionCapabilitiesDeclaredType0Limits
    display_name: str | Unset = UNSET
    vendor: str | Unset = UNSET
    system_type: str | Unset = UNSET
    description: str | Unset = UNSET
    hosting: str | Unset = UNSET
    publisher: str | Unset = UNSET
    assurance: str | Unset = UNSET
    environments: list[str] | Unset = UNSET
    released_at: datetime.date | Unset = UNSET
    deprecated_at: datetime.date | None | Unset = UNSET
    expires_at: datetime.date | None | Unset = UNSET
    successor: None | str | Unset = UNSET
    docs_url: None | str | Unset = UNSET
    readiness: ConnectorReadiness | Unset = UNSET
    """ How far this connector version has been proven, with the evidence. label is written by Tubebe from the state
    and the evidence and is the only status text to show: until a run on an authorised customer system it starts
    "Contract-tested — awaiting live <system> validation". certification_pending and certified come only from the
    certificate register (a signed certificate for this exact version), never from the manifest. Present on every
    connector Tubebe publishes; clients must tolerate its absence on others and new state values. """
    supported_versions: list[str] | Unset = UNSET
    support: ConnectorSupport | Unset = UNSET
    licence: str | Unset = UNSET
    changes: str | Unset = UNSET
    scopes: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        format_ = self.format_

        connector = self.connector

        version = self.version

        documents = []
        for documents_item_data in self.documents:
            documents_item = documents_item_data.to_dict()
            documents.append(documents_item)

        features = self.features.to_dict()

        refused = []
        for refused_item_data in self.refused:
            refused_item = refused_item_data.to_dict()
            refused.append(refused_item)

        limits = self.limits.to_dict()

        display_name = self.display_name

        vendor = self.vendor

        system_type = self.system_type

        description = self.description

        hosting = self.hosting

        publisher = self.publisher

        assurance = self.assurance

        environments: list[str] | Unset = UNSET
        if not isinstance(self.environments, Unset):
            environments = self.environments

        released_at: str | Unset = UNSET
        if not isinstance(self.released_at, Unset):
            released_at = self.released_at.isoformat()

        deprecated_at: None | str | Unset
        if isinstance(self.deprecated_at, Unset):
            deprecated_at = UNSET
        elif isinstance(self.deprecated_at, datetime.date):
            deprecated_at = self.deprecated_at.isoformat()
        else:
            deprecated_at = self.deprecated_at

        expires_at: None | str | Unset
        if isinstance(self.expires_at, Unset):
            expires_at = UNSET
        elif isinstance(self.expires_at, datetime.date):
            expires_at = self.expires_at.isoformat()
        else:
            expires_at = self.expires_at

        successor: None | str | Unset
        if isinstance(self.successor, Unset):
            successor = UNSET
        else:
            successor = self.successor

        docs_url: None | str | Unset
        if isinstance(self.docs_url, Unset):
            docs_url = UNSET
        else:
            docs_url = self.docs_url

        readiness: dict[str, Any] | Unset = UNSET
        if not isinstance(self.readiness, Unset):
            readiness = self.readiness.to_dict()

        supported_versions: list[str] | Unset = UNSET
        if not isinstance(self.supported_versions, Unset):
            supported_versions = self.supported_versions

        support: dict[str, Any] | Unset = UNSET
        if not isinstance(self.support, Unset):
            support = self.support.to_dict()

        licence = self.licence

        changes = self.changes

        scopes: list[str] | Unset = UNSET
        if not isinstance(self.scopes, Unset):
            scopes = self.scopes

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "format": format_,
                "connector": connector,
                "version": version,
                "documents": documents,
                "features": features,
                "refused": refused,
                "limits": limits,
            }
        )
        if display_name is not UNSET:
            field_dict["display_name"] = display_name
        if vendor is not UNSET:
            field_dict["vendor"] = vendor
        if system_type is not UNSET:
            field_dict["system_type"] = system_type
        if description is not UNSET:
            field_dict["description"] = description
        if hosting is not UNSET:
            field_dict["hosting"] = hosting
        if publisher is not UNSET:
            field_dict["publisher"] = publisher
        if assurance is not UNSET:
            field_dict["assurance"] = assurance
        if environments is not UNSET:
            field_dict["environments"] = environments
        if released_at is not UNSET:
            field_dict["released_at"] = released_at
        if deprecated_at is not UNSET:
            field_dict["deprecated_at"] = deprecated_at
        if expires_at is not UNSET:
            field_dict["expires_at"] = expires_at
        if successor is not UNSET:
            field_dict["successor"] = successor
        if docs_url is not UNSET:
            field_dict["docs_url"] = docs_url
        if readiness is not UNSET:
            field_dict["readiness"] = readiness
        if supported_versions is not UNSET:
            field_dict["supported_versions"] = supported_versions
        if support is not UNSET:
            field_dict["support"] = support
        if licence is not UNSET:
            field_dict["licence"] = licence
        if changes is not UNSET:
            field_dict["changes"] = changes
        if scopes is not UNSET:
            field_dict["scopes"] = scopes

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.connection_capabilities_declared_type_0_features import (
            ConnectionCapabilitiesDeclaredType0Features,
        )
        from ..models.connection_capabilities_declared_type_0_limits import (
            ConnectionCapabilitiesDeclaredType0Limits,
        )
        from ..models.connection_capabilities_declared_type_0_refused_item import (
            ConnectionCapabilitiesDeclaredType0RefusedItem,
        )
        from ..models.connector_document import ConnectorDocument
        from ..models.connector_readiness import ConnectorReadiness
        from ..models.connector_support import ConnectorSupport

        d = dict(src_dict)
        format_ = d.pop("format")

        connector = d.pop("connector")

        version = d.pop("version")

        documents = []
        _documents = d.pop("documents")
        for documents_item_data in _documents:
            documents_item = ConnectorDocument.from_dict(documents_item_data)

            documents.append(documents_item)

        features = ConnectionCapabilitiesDeclaredType0Features.from_dict(
            d.pop("features")
        )

        refused = []
        _refused = d.pop("refused")
        for refused_item_data in _refused:
            refused_item = ConnectionCapabilitiesDeclaredType0RefusedItem.from_dict(
                refused_item_data
            )

            refused.append(refused_item)

        limits = ConnectionCapabilitiesDeclaredType0Limits.from_dict(d.pop("limits"))

        display_name = d.pop("display_name", UNSET)

        vendor = d.pop("vendor", UNSET)

        system_type = d.pop("system_type", UNSET)

        description = d.pop("description", UNSET)

        hosting = d.pop("hosting", UNSET)

        publisher = d.pop("publisher", UNSET)

        assurance = d.pop("assurance", UNSET)

        environments = cast(list[str], d.pop("environments", UNSET))

        _released_at = d.pop("released_at", UNSET)
        released_at: datetime.date | Unset
        if isinstance(_released_at, Unset):
            released_at = UNSET
        else:
            released_at = datetime.date.fromisoformat(_released_at)

        def _parse_deprecated_at(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                deprecated_at_type_0 = datetime.date.fromisoformat(data)

                return deprecated_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        deprecated_at = _parse_deprecated_at(d.pop("deprecated_at", UNSET))

        def _parse_expires_at(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                expires_at_type_0 = datetime.date.fromisoformat(data)

                return expires_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        expires_at = _parse_expires_at(d.pop("expires_at", UNSET))

        def _parse_successor(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        successor = _parse_successor(d.pop("successor", UNSET))

        def _parse_docs_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        docs_url = _parse_docs_url(d.pop("docs_url", UNSET))

        _readiness = d.pop("readiness", UNSET)
        readiness: ConnectorReadiness | Unset
        if isinstance(_readiness, Unset):
            readiness = UNSET
        else:
            readiness = ConnectorReadiness.from_dict(_readiness)

        supported_versions = cast(list[str], d.pop("supported_versions", UNSET))

        _support = d.pop("support", UNSET)
        support: ConnectorSupport | Unset
        if isinstance(_support, Unset):
            support = UNSET
        else:
            support = ConnectorSupport.from_dict(_support)

        licence = d.pop("licence", UNSET)

        changes = d.pop("changes", UNSET)

        scopes = cast(list[str], d.pop("scopes", UNSET))

        connection_capabilities_declared_type_0 = cls(
            format_=format_,
            connector=connector,
            version=version,
            documents=documents,
            features=features,
            refused=refused,
            limits=limits,
            display_name=display_name,
            vendor=vendor,
            system_type=system_type,
            description=description,
            hosting=hosting,
            publisher=publisher,
            assurance=assurance,
            environments=environments,
            released_at=released_at,
            deprecated_at=deprecated_at,
            expires_at=expires_at,
            successor=successor,
            docs_url=docs_url,
            readiness=readiness,
            supported_versions=supported_versions,
            support=support,
            licence=licence,
            changes=changes,
            scopes=scopes,
        )

        connection_capabilities_declared_type_0.additional_properties = d
        return connection_capabilities_declared_type_0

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
