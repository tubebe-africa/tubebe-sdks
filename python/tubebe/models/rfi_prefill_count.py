# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="RfiPrefillCount")


@_attrs_define
class RfiPrefillCount:
    join_band: str
    """ The band given at Join (for example 51_200, not_tracked). """
    join_measure: str
    """ The Join measure it came from. """
    typical: int | Unset = UNSET
    """ The exact count given at Join, if one was. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        join_band = self.join_band

        join_measure = self.join_measure

        typical = self.typical

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "join_band": join_band,
                "join_measure": join_measure,
            }
        )
        if typical is not UNSET:
            field_dict["typical"] = typical

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        join_band = d.pop("join_band")

        join_measure = d.pop("join_measure")

        typical = d.pop("typical", UNSET)

        rfi_prefill_count = cls(
            join_band=join_band,
            join_measure=join_measure,
            typical=typical,
        )

        rfi_prefill_count.additional_properties = d
        return rfi_prefill_count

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
