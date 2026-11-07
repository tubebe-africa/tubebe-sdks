# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="SharedConsignmentConsignmentBuyer")


@_attrs_define
class SharedConsignmentConsignmentBuyer:
    id: str | Unset = UNSET
    name: str | Unset = UNSET
    name_withheld: bool | Unset = UNSET
    trade_address: None | str | Unset = UNSET
    country: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        name_withheld = self.name_withheld

        trade_address: None | str | Unset
        if isinstance(self.trade_address, Unset):
            trade_address = UNSET
        else:
            trade_address = self.trade_address

        country: None | str | Unset
        if isinstance(self.country, Unset):
            country = UNSET
        else:
            country = self.country

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if name_withheld is not UNSET:
            field_dict["name_withheld"] = name_withheld
        if trade_address is not UNSET:
            field_dict["trade_address"] = trade_address
        if country is not UNSET:
            field_dict["country"] = country

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        name = d.pop("name", UNSET)

        name_withheld = d.pop("name_withheld", UNSET)

        def _parse_trade_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        trade_address = _parse_trade_address(d.pop("trade_address", UNSET))

        def _parse_country(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        country = _parse_country(d.pop("country", UNSET))

        shared_consignment_consignment_buyer = cls(
            id=id,
            name=name,
            name_withheld=name_withheld,
            trade_address=trade_address,
            country=country,
        )

        return shared_consignment_consignment_buyer
