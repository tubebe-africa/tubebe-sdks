# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from typing_extensions import Self

T = TypeVar("T", bound="DirectoryParty")


@_attrs_define
class DirectoryParty:
    """An organisation as a shared view shows it: registered business name and Trade Address only (directory data). A sole
    trader's name is withheld (name_withheld true).

    """

    id: str
    name: str
    name_withheld: bool
    trade_address: None | str

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        name_withheld = self.name_withheld

        trade_address: None | str
        trade_address = self.trade_address

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "name": name,
                "name_withheld": name_withheld,
                "trade_address": trade_address,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        name_withheld = d.pop("name_withheld")

        def _parse_trade_address(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        trade_address = _parse_trade_address(d.pop("trade_address"))

        directory_party = cls(
            id=id,
            name=name,
            name_withheld=name_withheld,
            trade_address=trade_address,
        )

        return directory_party
