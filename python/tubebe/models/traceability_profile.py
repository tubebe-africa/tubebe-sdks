# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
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

from ..models.traceability_profile_roles_item import (
    TraceabilityProfileRolesItem,
    check_traceability_profile_roles_item,
)
from ..models.traceability_profile_sectors_item import (
    TraceabilityProfileSectorsItem,
    check_traceability_profile_sectors_item,
)

T = TypeVar("T", bound="TraceabilityProfile")


@_attrs_define
class TraceabilityProfile:
    object_: Literal["traceability_profile"]
    organization_id: str
    roles: list[TraceabilityProfileRolesItem]
    sectors: list[TraceabilityProfileSectorsItem]
    export_markets: list[str]
    created_at: datetime.datetime
    updated_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_

        organization_id = self.organization_id

        roles = []
        for roles_item_data in self.roles:
            roles_item: str = roles_item_data
            roles.append(roles_item)

        sectors = []
        for sectors_item_data in self.sectors:
            sectors_item: str = sectors_item_data
            sectors.append(sectors_item)

        export_markets = self.export_markets

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "organization_id": organization_id,
                "roles": roles,
                "sectors": sectors,
                "export_markets": export_markets,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        object_ = cast(Literal["traceability_profile"], d.pop("object"))
        if object_ != "traceability_profile":
            raise ValueError(
                f"object must match const 'traceability_profile', got '{object_}'"
            )

        organization_id = d.pop("organization_id")

        roles = []
        _roles = d.pop("roles")
        for roles_item_data in _roles:
            roles_item = check_traceability_profile_roles_item(roles_item_data)

            roles.append(roles_item)

        sectors = []
        _sectors = d.pop("sectors")
        for sectors_item_data in _sectors:
            sectors_item = check_traceability_profile_sectors_item(sectors_item_data)

            sectors.append(sectors_item)

        export_markets = cast(list[str], d.pop("export_markets"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        traceability_profile = cls(
            object_=object_,
            organization_id=organization_id,
            roles=roles,
            sectors=sectors,
            export_markets=export_markets,
            created_at=created_at,
            updated_at=updated_at,
        )

        traceability_profile.additional_properties = d
        return traceability_profile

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
