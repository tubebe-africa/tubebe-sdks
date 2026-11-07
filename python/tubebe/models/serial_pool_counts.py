# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

T = TypeVar("T", bound="SerialPoolCounts")


@_attrs_define
class SerialPoolCounts:
    issued: int
    """ Not yet commissioned. """
    commissioned: int
    decommissioned: int
    voided: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        issued = self.issued

        commissioned = self.commissioned

        decommissioned = self.decommissioned

        voided = self.voided

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "issued": issued,
                "commissioned": commissioned,
                "decommissioned": decommissioned,
                "voided": voided,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        issued = d.pop("issued")

        commissioned = d.pop("commissioned")

        decommissioned = d.pop("decommissioned")

        voided = d.pop("voided")

        serial_pool_counts = cls(
            issued=issued,
            commissioned=commissioned,
            decommissioned=decommissioned,
            voided=voided,
        )

        serial_pool_counts.additional_properties = d
        return serial_pool_counts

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
