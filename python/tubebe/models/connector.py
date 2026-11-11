# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import (
    TYPE_CHECKING,
    Any,
    Literal,
    TypeVar,
    cast,
)

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.connector_assurance import ConnectorAssurance, check_connector_assurance
from ..models.connector_environments_item import (
    ConnectorEnvironmentsItem,
    check_connector_environments_item,
)
from ..models.connector_hosting import ConnectorHosting, check_connector_hosting
from ..models.connector_system_type import (
    ConnectorSystemType,
    check_connector_system_type,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.connector_document import ConnectorDocument
    from ..models.connector_features import ConnectorFeatures
    from ..models.connector_limits import ConnectorLimits
    from ..models.connector_readiness import ConnectorReadiness
    from ..models.connector_refused_item import ConnectorRefusedItem
    from ..models.connector_support import ConnectorSupport
    from ..models.connector_versions_item import ConnectorVersionsItem


T = TypeVar("T", bound="Connector")


@_attrs_define
class Connector:
    """A catalogued connector at one version: its declared capability manifest, which says what it does and does not do.
    Nothing here is a measured claim; a connection's measured latency and uptime are in GET
    /connections/{id}/capabilities. The connector name is permanent and never reused.

    """

    object_: Literal["connector"]
    format_: Literal["tubebe.connector/1"]
    connector: str
    version: str
    current: bool
    """ This is the version latest resolves to today. """
    display_name: str
    vendor: str
    """ The external system's vendor. """
    system_type: ConnectorSystemType
    description: str
    hosting: ConnectorHosting
    """ Where it runs: inside your system (a plug-in or module), run by Tubebe, an agent on your premises, run by
    its partner, or in your integration platform. """
    publisher: str
    assurance: ConnectorAssurance
    """ tested_by_tubebe: tested by Tubebe, not certified (the certification harness comes later). certified: passed
    the certification scenarios. """
    environments: list[ConnectorEnvironmentsItem]
    released_at: datetime.date
    deprecated_at: datetime.date | None
    expires_at: datetime.date | None
    """ At least twelve months after deprecated_at. """
    successor: None | str
    documents: list[ConnectorDocument]
    features: ConnectorFeatures
    """ The questions integrators ask first, each supported, unsupported or not_applicable: partial_acceptance,
    partial_shipment, backorders, credit_notes, lot_and_expiry, serials, kra_pin, etims_references, stock_snapshots,
    stock_of_record_external, price_lists, units_of_measure. A key that is absent is not declared. Clients must
    tolerate new keys. """
    refused: list[ConnectorRefusedItem]
    """ What it deliberately does not do, and why. """
    limits: ConnectorLimits
    """ Its limits and the source system's (page sizes, rate limits). """
    docs_url: None | str
    versions: list[ConnectorVersionsItem]
    """ Every version offered in this environment, newest first. """
    readiness: ConnectorReadiness | Unset = UNSET
    """ How far this connector version has been proven, with the evidence. label is written by Tubebe from the state
    and the evidence and is the only status text to show: until a run on an authorised customer system it starts
    "Contract-tested — awaiting live <system> validation". certification_pending and certified come only from the
    certificate register (a signed certificate for this exact version), never from the manifest. Present on every
    connector Tubebe publishes; clients must tolerate its absence on others and new state values. """
    supported_versions: list[str] | Unset = UNSET
    """ The vendor product and API versions this connector version supports. """
    support: ConnectorSupport | Unset = UNSET
    licence: str | Unset = UNSET
    """ The licence of the connector and of any part installed in your system. """
    changes: str | Unset = UNSET
    """ What changed in this version. """
    scopes: list[str] | Unset = UNSET
    """ The API scopes the connector needs on your organisation, worked out from its code. Its Partner Directory
    listing declares exactly these. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_

        format_ = self.format_

        connector = self.connector

        version = self.version

        current = self.current

        display_name = self.display_name

        vendor = self.vendor

        system_type: str = self.system_type

        description = self.description

        hosting: str = self.hosting

        publisher = self.publisher

        assurance: str = self.assurance

        environments = []
        for environments_item_data in self.environments:
            environments_item: str = environments_item_data
            environments.append(environments_item)

        released_at = self.released_at.isoformat()

        deprecated_at: None | str
        if isinstance(self.deprecated_at, datetime.date):
            deprecated_at = self.deprecated_at.isoformat()
        else:
            deprecated_at = self.deprecated_at

        expires_at: None | str
        if isinstance(self.expires_at, datetime.date):
            expires_at = self.expires_at.isoformat()
        else:
            expires_at = self.expires_at

        successor: None | str
        successor = self.successor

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

        docs_url: None | str
        docs_url = self.docs_url

        versions = []
        for versions_item_data in self.versions:
            versions_item = versions_item_data.to_dict()
            versions.append(versions_item)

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
                "object": object_,
                "format": format_,
                "connector": connector,
                "version": version,
                "current": current,
                "display_name": display_name,
                "vendor": vendor,
                "system_type": system_type,
                "description": description,
                "hosting": hosting,
                "publisher": publisher,
                "assurance": assurance,
                "environments": environments,
                "released_at": released_at,
                "deprecated_at": deprecated_at,
                "expires_at": expires_at,
                "successor": successor,
                "documents": documents,
                "features": features,
                "refused": refused,
                "limits": limits,
                "docs_url": docs_url,
                "versions": versions,
            }
        )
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
        from ..models.connector_document import ConnectorDocument
        from ..models.connector_features import ConnectorFeatures
        from ..models.connector_limits import ConnectorLimits
        from ..models.connector_readiness import ConnectorReadiness
        from ..models.connector_refused_item import (
            ConnectorRefusedItem,
        )
        from ..models.connector_support import ConnectorSupport
        from ..models.connector_versions_item import (
            ConnectorVersionsItem,
        )

        d = dict(src_dict)
        object_ = cast(Literal["connector"], d.pop("object"))
        if object_ != "connector":
            raise ValueError(f"object must match const 'connector', got '{object_}'")

        format_ = cast(Literal["tubebe.connector/1"], d.pop("format"))
        if format_ != "tubebe.connector/1":
            raise ValueError(
                f"format must match const 'tubebe.connector/1', got '{format_}'"
            )

        connector = d.pop("connector")

        version = d.pop("version")

        current = d.pop("current")

        display_name = d.pop("display_name")

        vendor = d.pop("vendor")

        system_type = check_connector_system_type(d.pop("system_type"))

        description = d.pop("description")

        hosting = check_connector_hosting(d.pop("hosting"))

        publisher = d.pop("publisher")

        assurance = check_connector_assurance(d.pop("assurance"))

        environments = []
        _environments = d.pop("environments")
        for environments_item_data in _environments:
            environments_item = check_connector_environments_item(
                environments_item_data
            )

            environments.append(environments_item)

        released_at = datetime.date.fromisoformat(d.pop("released_at"))

        def _parse_deprecated_at(data: object) -> datetime.date | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                deprecated_at_type_0 = datetime.date.fromisoformat(data)

                return deprecated_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None, data)

        deprecated_at = _parse_deprecated_at(d.pop("deprecated_at"))

        def _parse_expires_at(data: object) -> datetime.date | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                expires_at_type_0 = datetime.date.fromisoformat(data)

                return expires_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None, data)

        expires_at = _parse_expires_at(d.pop("expires_at"))

        def _parse_successor(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        successor = _parse_successor(d.pop("successor"))

        documents = []
        _documents = d.pop("documents")
        for documents_item_data in _documents:
            documents_item = ConnectorDocument.from_dict(documents_item_data)

            documents.append(documents_item)

        features = ConnectorFeatures.from_dict(d.pop("features"))

        refused = []
        _refused = d.pop("refused")
        for refused_item_data in _refused:
            refused_item = ConnectorRefusedItem.from_dict(refused_item_data)

            refused.append(refused_item)

        limits = ConnectorLimits.from_dict(d.pop("limits"))

        def _parse_docs_url(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        docs_url = _parse_docs_url(d.pop("docs_url"))

        versions = []
        _versions = d.pop("versions")
        for versions_item_data in _versions:
            versions_item = ConnectorVersionsItem.from_dict(versions_item_data)

            versions.append(versions_item)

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

        connector = cls(
            object_=object_,
            format_=format_,
            connector=connector,
            version=version,
            current=current,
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
            documents=documents,
            features=features,
            refused=refused,
            limits=limits,
            docs_url=docs_url,
            versions=versions,
            readiness=readiness,
            supported_versions=supported_versions,
            support=support,
            licence=licence,
            changes=changes,
            scopes=scopes,
        )

        connector.additional_properties = d
        return connector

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
