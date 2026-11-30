# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

T = TypeVar("T", bound="NightSurcharge")


@_attrs_define
class NightSurcharge:
    """A percent of the charge when the pickup's local time is in the window [start, end); the window may cross midnight."""

    percent: str
    """ 0 to 100. """
    start: str
    end: str

    def to_dict(self) -> dict[str, Any]:
        percent = self.percent

        start = self.start

        end = self.end

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "percent": percent,
                "start": start,
                "end": end,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        percent = d.pop("percent")

        start = d.pop("start")

        end = d.pop("end")

        night_surcharge = cls(
            percent=percent,
            start=start,
            end=end,
        )

        return night_surcharge
