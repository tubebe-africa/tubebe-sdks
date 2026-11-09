# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import (
    Any,
    Literal,
    TypeVar,
    cast,
)

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

T = TypeVar("T", bound="ControlNumbers")


@_attrs_define
class ControlNumbers:
    """Numbers allocated once and never again (until the sequence wraps past its max to its start, as the partner's syntax
    expects).

    """

    object_: Literal["control_numbers"]
    connection_id: str
    kind: str
    first: int
    last: int
    numbers: list[str]
    """ Formatted with the sequence's prefix and width, in order. """
    wrapped: bool
    """ The allocation passed max and started again at start. """
    profile_version: int
    """ The profile version whose sequence settings were used. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_

        connection_id = self.connection_id

        kind = self.kind

        first = self.first

        last = self.last

        numbers = self.numbers

        wrapped = self.wrapped

        profile_version = self.profile_version

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "connection_id": connection_id,
                "kind": kind,
                "first": first,
                "last": last,
                "numbers": numbers,
                "wrapped": wrapped,
                "profile_version": profile_version,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        object_ = cast(Literal["control_numbers"], d.pop("object"))
        if object_ != "control_numbers":
            raise ValueError(
                f"object must match const 'control_numbers', got '{object_}'"
            )

        connection_id = d.pop("connection_id")

        kind = d.pop("kind")

        first = d.pop("first")

        last = d.pop("last")

        numbers = cast(list[str], d.pop("numbers"))

        wrapped = d.pop("wrapped")

        profile_version = d.pop("profile_version")

        control_numbers = cls(
            object_=object_,
            connection_id=connection_id,
            kind=kind,
            first=first,
            last=last,
            numbers=numbers,
            wrapped=wrapped,
            profile_version=profile_version,
        )

        control_numbers.additional_properties = d
        return control_numbers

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
