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
from typing_extensions import Self

from ..models.grantee_kind import GranteeKind, check_grantee_kind

if TYPE_CHECKING:
    from ..models.eligible_grantee_purposes_item import EligibleGranteePurposesItem


T = TypeVar("T", bound="EligibleGrantee")


@_attrs_define
class EligibleGrantee:
    """A Tubebe-registered recipient (CA-3) and, per purpose it may receive, the packages that purpose allows."""

    id: str
    object_: Literal["eligible_grantee"]
    name: str
    trade_address: None | str
    kind: GranteeKind
    licence_authority: None | str
    """ CBK, SASRA, IRA, ICPAK…; empty for a regulator. """
    purposes: list[EligibleGranteePurposesItem]

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        object_ = self.object_

        name = self.name

        trade_address: None | str
        trade_address = self.trade_address

        kind: str = self.kind

        licence_authority: None | str
        licence_authority = self.licence_authority

        purposes = []
        for purposes_item_data in self.purposes:
            purposes_item = purposes_item_data.to_dict()
            purposes.append(purposes_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "object": object_,
                "name": name,
                "trade_address": trade_address,
                "kind": kind,
                "licence_authority": licence_authority,
                "purposes": purposes,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.eligible_grantee_purposes_item import (
            EligibleGranteePurposesItem,
        )

        d = dict(src_dict)
        id = d.pop("id")

        object_ = cast(Literal["eligible_grantee"], d.pop("object"))
        if object_ != "eligible_grantee":
            raise ValueError(
                f"object must match const 'eligible_grantee', got '{object_}'"
            )

        name = d.pop("name")

        def _parse_trade_address(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        trade_address = _parse_trade_address(d.pop("trade_address"))

        kind = check_grantee_kind(d.pop("kind"))

        def _parse_licence_authority(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        licence_authority = _parse_licence_authority(d.pop("licence_authority"))

        purposes = []
        _purposes = d.pop("purposes")
        for purposes_item_data in _purposes:
            purposes_item = EligibleGranteePurposesItem.from_dict(purposes_item_data)

            purposes.append(purposes_item)

        eligible_grantee = cls(
            id=id,
            object_=object_,
            name=name,
            trade_address=trade_address,
            kind=kind,
            licence_authority=licence_authority,
            purposes=purposes,
        )

        return eligible_grantee
