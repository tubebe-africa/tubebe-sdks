# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

T = TypeVar("T", bound="ConnectionUsageConnectionsItemDocuments")


@_attrs_define
class ConnectionUsageConnectionsItemDocuments:
    """The documents its connector recorded in the month, by outcome."""

    synced: int
    failed: int
    dead_lettered: int
    skipped: int
    in_flight: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        synced = self.synced

        failed = self.failed

        dead_lettered = self.dead_lettered

        skipped = self.skipped

        in_flight = self.in_flight

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "synced": synced,
                "failed": failed,
                "dead_lettered": dead_lettered,
                "skipped": skipped,
                "in_flight": in_flight,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        synced = d.pop("synced")

        failed = d.pop("failed")

        dead_lettered = d.pop("dead_lettered")

        skipped = d.pop("skipped")

        in_flight = d.pop("in_flight")

        connection_usage_connections_item_documents = cls(
            synced=synced,
            failed=failed,
            dead_lettered=dead_lettered,
            skipped=skipped,
            in_flight=in_flight,
        )

        connection_usage_connections_item_documents.additional_properties = d
        return connection_usage_connections_item_documents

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
