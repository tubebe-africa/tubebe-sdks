# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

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

if TYPE_CHECKING:
    from ..models.connection_capabilities_declared_type_0 import (
        ConnectionCapabilitiesDeclaredType0,
    )
    from ..models.connection_capabilities_health import ConnectionCapabilitiesHealth
    from ..models.connection_capabilities_measured import ConnectionCapabilitiesMeasured
    from ..models.connector_deprecation import ConnectorDeprecation


T = TypeVar("T", bound="ConnectionCapabilities")


@_attrs_define
class ConnectionCapabilities:
    """What a connection does, declared and measured. declared is the manifest of the connector version it runs (null when
    it names no catalogued connector). measured is computed by Tubebe from the syncs the connection reported (PATCH
    /connections/{id} with last_sync_at and last_sync_status, and last_sync_latency_ms): uptime is the share of syncs
    that did not fail (a business's own data errors are per document, integration exceptions, and never count against
    it), and latency the reported sync durations. Each figure is null until the window holds min_sample reports.

    """

    object_: Literal["connection_capabilities"]
    connection_id: str
    connector: None | str
    connector_version: None | str
    declared: ConnectionCapabilitiesDeclaredType0 | None
    """ The pinned version's manifest (as Connector, without object, current and versions), or null. """
    deprecation: ConnectorDeprecation | None
    measured: ConnectionCapabilitiesMeasured
    health: ConnectionCapabilitiesHealth
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.connection_capabilities_declared_type_0 import (
            ConnectionCapabilitiesDeclaredType0,
        )
        from ..models.connector_deprecation import ConnectorDeprecation

        object_ = self.object_

        connection_id = self.connection_id

        connector: None | str
        connector = self.connector

        connector_version: None | str
        connector_version = self.connector_version

        declared: dict[str, Any] | None
        if isinstance(self.declared, ConnectionCapabilitiesDeclaredType0):
            declared = self.declared.to_dict()
        else:
            declared = self.declared

        deprecation: dict[str, Any] | None
        if isinstance(self.deprecation, ConnectorDeprecation):
            deprecation = self.deprecation.to_dict()
        else:
            deprecation = self.deprecation

        measured = self.measured.to_dict()

        health = self.health.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "connection_id": connection_id,
                "connector": connector,
                "connector_version": connector_version,
                "declared": declared,
                "deprecation": deprecation,
                "measured": measured,
                "health": health,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.connection_capabilities_declared_type_0 import (
            ConnectionCapabilitiesDeclaredType0,
        )
        from ..models.connection_capabilities_health import (
            ConnectionCapabilitiesHealth,
        )
        from ..models.connection_capabilities_measured import (
            ConnectionCapabilitiesMeasured,
        )
        from ..models.connector_deprecation import ConnectorDeprecation

        d = dict(src_dict)
        object_ = cast(Literal["connection_capabilities"], d.pop("object"))
        if object_ != "connection_capabilities":
            raise ValueError(
                f"object must match const 'connection_capabilities', got '{object_}'"
            )

        connection_id = d.pop("connection_id")

        def _parse_connector(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        connector = _parse_connector(d.pop("connector"))

        def _parse_connector_version(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        connector_version = _parse_connector_version(d.pop("connector_version"))

        def _parse_declared(data: object) -> ConnectionCapabilitiesDeclaredType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                declared_type_0 = ConnectionCapabilitiesDeclaredType0.from_dict(data)

                return declared_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ConnectionCapabilitiesDeclaredType0 | None, data)

        declared = _parse_declared(d.pop("declared"))

        def _parse_deprecation(data: object) -> ConnectorDeprecation | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                deprecation_type_0 = ConnectorDeprecation.from_dict(data)

                return deprecation_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ConnectorDeprecation | None, data)

        deprecation = _parse_deprecation(d.pop("deprecation"))

        measured = ConnectionCapabilitiesMeasured.from_dict(d.pop("measured"))

        health = ConnectionCapabilitiesHealth.from_dict(d.pop("health"))

        connection_capabilities = cls(
            object_=object_,
            connection_id=connection_id,
            connector=connector,
            connector_version=connector_version,
            declared=declared,
            deprecation=deprecation,
            measured=measured,
            health=health,
        )

        connection_capabilities.additional_properties = d
        return connection_capabilities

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
