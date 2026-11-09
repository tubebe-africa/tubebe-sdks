# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="ControlNumberSequence")


@_attrs_define
class ControlNumberSequence:
    start: int | Unset = UNSET
    """ The first number (default 1). """
    max_: int | Unset = UNSET
    """ The last number before the sequence wraps to start (default 999999999). """
    width: int | Unset = UNSET
    """ Zero-padded to this width; 0 for none. """
    prefix: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        start = self.start

        max_ = self.max_

        width = self.width

        prefix = self.prefix

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if start is not UNSET:
            field_dict["start"] = start
        if max_ is not UNSET:
            field_dict["max"] = max_
        if width is not UNSET:
            field_dict["width"] = width
        if prefix is not UNSET:
            field_dict["prefix"] = prefix

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        start = d.pop("start", UNSET)

        max_ = d.pop("max", UNSET)

        width = d.pop("width", UNSET)

        prefix = d.pop("prefix", UNSET)

        control_number_sequence = cls(
            start=start,
            max_=max_,
            width=width,
            prefix=prefix,
        )

        return control_number_sequence
