# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.traceability_profile_input_roles_item import (
    TraceabilityProfileInputRolesItem,
    check_traceability_profile_input_roles_item,
)
from ..models.traceability_profile_input_sectors_item import (
    TraceabilityProfileInputSectorsItem,
    check_traceability_profile_input_sectors_item,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="TraceabilityProfileInput")


@_attrs_define
class TraceabilityProfileInput:
    roles: list[TraceabilityProfileInputRolesItem] | Unset = UNSET
    sectors: list[TraceabilityProfileInputSectorsItem] | Unset = UNSET
    export_markets: list[str] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        roles: list[str] | Unset = UNSET
        if not isinstance(self.roles, Unset):
            roles = []
            for roles_item_data in self.roles:
                roles_item: str = roles_item_data
                roles.append(roles_item)

        sectors: list[str] | Unset = UNSET
        if not isinstance(self.sectors, Unset):
            sectors = []
            for sectors_item_data in self.sectors:
                sectors_item: str = sectors_item_data
                sectors.append(sectors_item)

        export_markets: list[str] | Unset = UNSET
        if not isinstance(self.export_markets, Unset):
            export_markets = self.export_markets

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if roles is not UNSET:
            field_dict["roles"] = roles
        if sectors is not UNSET:
            field_dict["sectors"] = sectors
        if export_markets is not UNSET:
            field_dict["export_markets"] = export_markets

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        _roles = d.pop("roles", UNSET)
        roles: list[TraceabilityProfileInputRolesItem] | Unset = UNSET
        if _roles is not UNSET:
            roles = []
            for roles_item_data in _roles:
                roles_item = check_traceability_profile_input_roles_item(
                    roles_item_data
                )

                roles.append(roles_item)

        _sectors = d.pop("sectors", UNSET)
        sectors: list[TraceabilityProfileInputSectorsItem] | Unset = UNSET
        if _sectors is not UNSET:
            sectors = []
            for sectors_item_data in _sectors:
                sectors_item = check_traceability_profile_input_sectors_item(
                    sectors_item_data
                )

                sectors.append(sectors_item)

        export_markets = cast(list[str], d.pop("export_markets", UNSET))

        traceability_profile_input = cls(
            roles=roles,
            sectors=sectors,
            export_markets=export_markets,
        )

        return traceability_profile_input
