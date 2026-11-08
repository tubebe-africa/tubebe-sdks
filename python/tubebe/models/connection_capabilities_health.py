# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.connection_capabilities_health_last_sync_status_type_1 import (
    ConnectionCapabilitiesHealthLastSyncStatusType1,
    check_connection_capabilities_health_last_sync_status_type_1,
)
from ..models.connection_capabilities_health_last_sync_status_type_2_type_1 import (
    ConnectionCapabilitiesHealthLastSyncStatusType2Type1,
    check_connection_capabilities_health_last_sync_status_type_2_type_1,
)
from ..models.connection_capabilities_health_last_sync_status_type_3_type_1 import (
    ConnectionCapabilitiesHealthLastSyncStatusType3Type1,
    check_connection_capabilities_health_last_sync_status_type_3_type_1,
)
from ..models.connection_capabilities_health_status import (
    ConnectionCapabilitiesHealthStatus,
    check_connection_capabilities_health_status,
)

T = TypeVar("T", bound="ConnectionCapabilitiesHealth")


@_attrs_define
class ConnectionCapabilitiesHealth:
    status: ConnectionCapabilitiesHealthStatus
    last_sync_at: datetime.datetime | None
    last_sync_status: (
        ConnectionCapabilitiesHealthLastSyncStatusType1
        | ConnectionCapabilitiesHealthLastSyncStatusType2Type1
        | ConnectionCapabilitiesHealthLastSyncStatusType3Type1
        | None
    )
    open_exceptions: int
    """ Integration exceptions open or retrying. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        status: str = self.status

        last_sync_at: None | str
        if isinstance(self.last_sync_at, datetime.datetime):
            last_sync_at = self.last_sync_at.isoformat()
        else:
            last_sync_at = self.last_sync_at

        last_sync_status: None | str
        if (
            isinstance(self.last_sync_status, str)
            or isinstance(self.last_sync_status, str)
            or isinstance(self.last_sync_status, str)
        ):
            last_sync_status = self.last_sync_status
        else:
            last_sync_status = self.last_sync_status

        open_exceptions = self.open_exceptions

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "status": status,
                "last_sync_at": last_sync_at,
                "last_sync_status": last_sync_status,
                "open_exceptions": open_exceptions,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        status = check_connection_capabilities_health_status(d.pop("status"))

        def _parse_last_sync_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_sync_at_type_0 = datetime.datetime.fromisoformat(data)

                return last_sync_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        last_sync_at = _parse_last_sync_at(d.pop("last_sync_at"))

        def _parse_last_sync_status(
            data: object,
        ) -> (
            ConnectionCapabilitiesHealthLastSyncStatusType1
            | ConnectionCapabilitiesHealthLastSyncStatusType2Type1
            | ConnectionCapabilitiesHealthLastSyncStatusType3Type1
            | None
        ):
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_sync_status_type_1 = (
                    check_connection_capabilities_health_last_sync_status_type_1(data)
                )

                return last_sync_status_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_sync_status_type_2_type_1 = (
                    check_connection_capabilities_health_last_sync_status_type_2_type_1(
                        data
                    )
                )

                return last_sync_status_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_sync_status_type_3_type_1 = (
                    check_connection_capabilities_health_last_sync_status_type_3_type_1(
                        data
                    )
                )

                return last_sync_status_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                ConnectionCapabilitiesHealthLastSyncStatusType1
                | ConnectionCapabilitiesHealthLastSyncStatusType2Type1
                | ConnectionCapabilitiesHealthLastSyncStatusType3Type1
                | None,
                data,
            )

        last_sync_status = _parse_last_sync_status(d.pop("last_sync_status"))

        open_exceptions = d.pop("open_exceptions")

        connection_capabilities_health = cls(
            status=status,
            last_sync_at=last_sync_at,
            last_sync_status=last_sync_status,
            open_exceptions=open_exceptions,
        )

        connection_capabilities_health.additional_properties = d
        return connection_capabilities_health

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
