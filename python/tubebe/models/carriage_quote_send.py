# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="CarriageQuoteSend")


@_attrs_define
class CarriageQuoteSend:
    calculation_id: str
    """ One of your own delivery price calculations: the quote copies its subtotal, VAT and total. """
    valid_until: datetime.datetime
    """ In the future, at most 90 days ahead. """
    show_lines: list[str] | Unset = UNSET
    """ The components of the calculation's lines to show the shipper (the amount only, never the rule). Empty or
    absent shows the total only. """

    def to_dict(self) -> dict[str, Any]:
        calculation_id = self.calculation_id

        valid_until = self.valid_until.isoformat()

        show_lines: list[str] | Unset = UNSET
        if not isinstance(self.show_lines, Unset):
            show_lines = self.show_lines

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "calculation_id": calculation_id,
                "valid_until": valid_until,
            }
        )
        if show_lines is not UNSET:
            field_dict["show_lines"] = show_lines

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        calculation_id = d.pop("calculation_id")

        valid_until = datetime.datetime.fromisoformat(d.pop("valid_until"))

        show_lines = cast(list[str], d.pop("show_lines", UNSET))

        carriage_quote_send = cls(
            calculation_id=calculation_id,
            valid_until=valid_until,
            show_lines=show_lines,
        )

        return carriage_quote_send
