# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import (
    TYPE_CHECKING,
    Any,
    Literal,
    TypeVar,
    cast,
)

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.handling_unit_2_contents_item import HandlingUnit2ContentsItem
    from ..models.handling_unit_2_totals import HandlingUnit2Totals


T = TypeVar("T", bound="HandlingUnit2")


@_attrs_define
class HandlingUnit2:
    object_: Literal["handling_unit"]
    sscc: str
    contents: list[HandlingUnit2ContentsItem]
    totals: HandlingUnit2Totals
    parent_sscc: None | str | Unset = UNSET
    known: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_

        sscc = self.sscc

        contents = []
        for contents_item_data in self.contents:
            contents_item = contents_item_data.to_dict()
            contents.append(contents_item)

        totals = self.totals.to_dict()

        parent_sscc: None | str | Unset
        if isinstance(self.parent_sscc, Unset):
            parent_sscc = UNSET
        else:
            parent_sscc = self.parent_sscc

        known = self.known

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "sscc": sscc,
                "contents": contents,
                "totals": totals,
            }
        )
        if parent_sscc is not UNSET:
            field_dict["parent_sscc"] = parent_sscc
        if known is not UNSET:
            field_dict["known"] = known

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.handling_unit_2_contents_item import (
            HandlingUnit2ContentsItem,
        )
        from ..models.handling_unit_2_totals import HandlingUnit2Totals

        d = dict(src_dict)
        object_ = cast(Literal["handling_unit"], d.pop("object"))
        if object_ != "handling_unit":
            raise ValueError(
                f"object must match const 'handling_unit', got '{object_}'"
            )

        sscc = d.pop("sscc")

        contents = []
        _contents = d.pop("contents")
        for contents_item_data in _contents:
            contents_item = HandlingUnit2ContentsItem.from_dict(contents_item_data)

            contents.append(contents_item)

        totals = HandlingUnit2Totals.from_dict(d.pop("totals"))

        def _parse_parent_sscc(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        parent_sscc = _parse_parent_sscc(d.pop("parent_sscc", UNSET))

        known = d.pop("known", UNSET)

        handling_unit_2 = cls(
            object_=object_,
            sscc=sscc,
            contents=contents,
            totals=totals,
            parent_sscc=parent_sscc,
            known=known,
        )

        handling_unit_2.additional_properties = d
        return handling_unit_2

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
