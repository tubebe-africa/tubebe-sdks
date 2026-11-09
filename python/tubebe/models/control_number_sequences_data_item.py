# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

T = TypeVar("T", bound="ControlNumberSequencesDataItem")


@_attrs_define
class ControlNumberSequencesDataItem:
    kind: str
    start: int
    max_: int
    width: int
    prefix: str
    last_allocated: int | None
    """ The last number allocated; null before the first allocation. """
    last_number: None | str
    """ That number as sent, with prefix and width. """
    next_number: str
    """ What the next allocation gives (after max, the start again). """
    wraps: int
    """ How often the sequence passed its max and started again. """
    last_allocated_at: datetime.datetime | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind

        start = self.start

        max_ = self.max_

        width = self.width

        prefix = self.prefix

        last_allocated: int | None
        last_allocated = self.last_allocated

        last_number: None | str
        last_number = self.last_number

        next_number = self.next_number

        wraps = self.wraps

        last_allocated_at: None | str
        if isinstance(self.last_allocated_at, datetime.datetime):
            last_allocated_at = self.last_allocated_at.isoformat()
        else:
            last_allocated_at = self.last_allocated_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "kind": kind,
                "start": start,
                "max": max_,
                "width": width,
                "prefix": prefix,
                "last_allocated": last_allocated,
                "last_number": last_number,
                "next_number": next_number,
                "wraps": wraps,
                "last_allocated_at": last_allocated_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        kind = d.pop("kind")

        start = d.pop("start")

        max_ = d.pop("max")

        width = d.pop("width")

        prefix = d.pop("prefix")

        def _parse_last_allocated(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        last_allocated = _parse_last_allocated(d.pop("last_allocated"))

        def _parse_last_number(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        last_number = _parse_last_number(d.pop("last_number"))

        next_number = d.pop("next_number")

        wraps = d.pop("wraps")

        def _parse_last_allocated_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_allocated_at_type_0 = datetime.datetime.fromisoformat(data)

                return last_allocated_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        last_allocated_at = _parse_last_allocated_at(d.pop("last_allocated_at"))

        control_number_sequences_data_item = cls(
            kind=kind,
            start=start,
            max_=max_,
            width=width,
            prefix=prefix,
            last_allocated=last_allocated,
            last_number=last_number,
            next_number=next_number,
            wraps=wraps,
            last_allocated_at=last_allocated_at,
        )

        control_number_sequences_data_item.additional_properties = d
        return control_number_sequences_data_item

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
