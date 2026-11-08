# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.stock_source_kind import StockSourceKind, check_stock_source_kind
from ..types import UNSET, Unset

T = TypeVar("T", bound="StockSource")


@_attrs_define
class StockSource:
    """Whose ledger a balance is. kind tubebe has no connection; kind external names the outlet's connection and its
    display name.

    """

    kind: StockSourceKind
    connection_id: str | Unset = UNSET
    system: str | Unset = UNSET
    """ The connection's display name. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        kind: str = self.kind

        connection_id = self.connection_id

        system = self.system

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "kind": kind,
            }
        )
        if connection_id is not UNSET:
            field_dict["connection_id"] = connection_id
        if system is not UNSET:
            field_dict["system"] = system

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        kind = check_stock_source_kind(d.pop("kind"))

        connection_id = d.pop("connection_id", UNSET)

        system = d.pop("system", UNSET)

        stock_source = cls(
            kind=kind,
            connection_id=connection_id,
            system=system,
        )

        stock_source.additional_properties = d
        return stock_source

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
