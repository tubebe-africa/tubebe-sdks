# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

if TYPE_CHECKING:
    from ..models.money import Money
    from ..models.quote_link_line import QuoteLinkLine


T = TypeVar("T", bound="QuoteLinkMonth")


@_attrs_define
class QuoteLinkMonth:
    total: Money
    """ A monetary amount. `amount` is a decimal string, never a float. """
    minimum_applies: bool
    """ The Enterprise monthly minimum tops this month up. """
    lines: list[QuoteLinkLine]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        total = self.total.to_dict()

        minimum_applies = self.minimum_applies

        lines = []
        for lines_item_data in self.lines:
            lines_item = lines_item_data.to_dict()
            lines.append(lines_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "total": total,
                "minimum_applies": minimum_applies,
                "lines": lines,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.money import Money
        from ..models.quote_link_line import QuoteLinkLine

        d = dict(src_dict)
        total = Money.from_dict(d.pop("total"))

        minimum_applies = d.pop("minimum_applies")

        lines = []
        _lines = d.pop("lines")
        for lines_item_data in _lines:
            lines_item = QuoteLinkLine.from_dict(lines_item_data)

            lines.append(lines_item)

        quote_link_month = cls(
            total=total,
            minimum_applies=minimum_applies,
            lines=lines,
        )

        quote_link_month.additional_properties = d
        return quote_link_month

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
