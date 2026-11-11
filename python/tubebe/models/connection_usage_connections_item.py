# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.connection_usage_connections_item_status import (
    ConnectionUsageConnectionsItemStatus,
    check_connection_usage_connections_item_status,
)

if TYPE_CHECKING:
    from ..models.connection_usage_connections_item_documents import (
        ConnectionUsageConnectionsItemDocuments,
    )


T = TypeVar("T", bound="ConnectionUsageConnectionsItem")


@_attrs_define
class ConnectionUsageConnectionsItem:
    connection_id: str
    display_name: str
    status: ConnectionUsageConnectionsItemStatus
    connector: None | str
    """ The catalogued connector it runs, if any. """
    calls: int
    """ Successful calls its connector made in the month (those that named the connection in Tubebe-Connection).
    Technical usage. """
    calls_unbilled: int
    """ The part of calls not billed as API calls: zero unless sync_unbilled is true and the connection runs a
    catalogued or listed connector; then each day's calls up to fair_use_per_day. """
    documents: ConnectionUsageConnectionsItemDocuments
    """ The documents its connector recorded in the month, by outcome. """
    open_exceptions: int
    """ Integration exceptions open or retrying now. """
    first_synced_at: datetime.datetime | None
    """ When it first synced a document, ever. """
    last_synced_at: datetime.datetime | None
    partners: int
    """ The trading partners named on the documents it synced, ever. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        connection_id = self.connection_id

        display_name = self.display_name

        status: str = self.status

        connector: None | str
        connector = self.connector

        calls = self.calls

        calls_unbilled = self.calls_unbilled

        documents = self.documents.to_dict()

        open_exceptions = self.open_exceptions

        first_synced_at: None | str
        if isinstance(self.first_synced_at, datetime.datetime):
            first_synced_at = self.first_synced_at.isoformat()
        else:
            first_synced_at = self.first_synced_at

        last_synced_at: None | str
        if isinstance(self.last_synced_at, datetime.datetime):
            last_synced_at = self.last_synced_at.isoformat()
        else:
            last_synced_at = self.last_synced_at

        partners = self.partners

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "connection_id": connection_id,
                "display_name": display_name,
                "status": status,
                "connector": connector,
                "calls": calls,
                "calls_unbilled": calls_unbilled,
                "documents": documents,
                "open_exceptions": open_exceptions,
                "first_synced_at": first_synced_at,
                "last_synced_at": last_synced_at,
                "partners": partners,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.connection_usage_connections_item_documents import (
            ConnectionUsageConnectionsItemDocuments,
        )

        d = dict(src_dict)
        connection_id = d.pop("connection_id")

        display_name = d.pop("display_name")

        status = check_connection_usage_connections_item_status(d.pop("status"))

        def _parse_connector(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        connector = _parse_connector(d.pop("connector"))

        calls = d.pop("calls")

        calls_unbilled = d.pop("calls_unbilled")

        documents = ConnectionUsageConnectionsItemDocuments.from_dict(
            d.pop("documents")
        )

        open_exceptions = d.pop("open_exceptions")

        def _parse_first_synced_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                first_synced_at_type_0 = datetime.datetime.fromisoformat(data)

                return first_synced_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        first_synced_at = _parse_first_synced_at(d.pop("first_synced_at"))

        def _parse_last_synced_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_synced_at_type_0 = datetime.datetime.fromisoformat(data)

                return last_synced_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        last_synced_at = _parse_last_synced_at(d.pop("last_synced_at"))

        partners = d.pop("partners")

        connection_usage_connections_item = cls(
            connection_id=connection_id,
            display_name=display_name,
            status=status,
            connector=connector,
            calls=calls,
            calls_unbilled=calls_unbilled,
            documents=documents,
            open_exceptions=open_exceptions,
            first_synced_at=first_synced_at,
            last_synced_at=last_synced_at,
            partners=partners,
        )

        connection_usage_connections_item.additional_properties = d
        return connection_usage_connections_item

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
