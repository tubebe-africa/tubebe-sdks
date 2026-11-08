# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.source_values_codes import SourceValuesCodes


T = TypeVar("T", bound="SourceValues")


@_attrs_define
class SourceValues:
    """What the source system itself said about this object, kept verbatim beside Tubebe's canonical fields (which stay
    authoritative): its own status and its description, its codes, and the local time it gave. Recorded with the
    connection that relayed it and when Tubebe received it. Shown to the connection's own organisation only (never to a
    counterparty); absent otherwise. Shown while connector_kit_enabled is on for your organisation.

    """

    connection_id: str
    recorded_at: datetime.datetime
    status: str | Unset = UNSET
    """ The source system's own status, verbatim (for example sale, done or Released). """
    status_description: str | Unset = UNSET
    codes: SourceValuesCodes | Unset = UNSET
    """ The source system's own codes by name (for example its state or reason code). """
    occurred_at_local: str | Unset = UNSET
    """ The time the source system gave, as it gave it: a local date-time without an offset. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        connection_id = self.connection_id

        recorded_at = self.recorded_at.isoformat()

        status = self.status

        status_description = self.status_description

        codes: dict[str, Any] | Unset = UNSET
        if not isinstance(self.codes, Unset):
            codes = self.codes.to_dict()

        occurred_at_local = self.occurred_at_local

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "connection_id": connection_id,
                "recorded_at": recorded_at,
            }
        )
        if status is not UNSET:
            field_dict["status"] = status
        if status_description is not UNSET:
            field_dict["status_description"] = status_description
        if codes is not UNSET:
            field_dict["codes"] = codes
        if occurred_at_local is not UNSET:
            field_dict["occurred_at_local"] = occurred_at_local

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.source_values_codes import SourceValuesCodes

        d = dict(src_dict)
        connection_id = d.pop("connection_id")

        recorded_at = datetime.datetime.fromisoformat(d.pop("recorded_at"))

        status = d.pop("status", UNSET)

        status_description = d.pop("status_description", UNSET)

        _codes = d.pop("codes", UNSET)
        codes: SourceValuesCodes | Unset
        if isinstance(_codes, Unset):
            codes = UNSET
        else:
            codes = SourceValuesCodes.from_dict(_codes)

        occurred_at_local = d.pop("occurred_at_local", UNSET)

        source_values = cls(
            connection_id=connection_id,
            recorded_at=recorded_at,
            status=status,
            status_description=status_description,
            codes=codes,
            occurred_at_local=occurred_at_local,
        )

        source_values.additional_properties = d
        return source_values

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
