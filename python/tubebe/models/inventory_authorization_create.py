# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.inventory_authorization_create_scopes_item import (
    InventoryAuthorizationCreateScopesItem,
    check_inventory_authorization_create_scopes_item,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="InventoryAuthorizationCreate")


@_attrs_define
class InventoryAuthorizationCreate:
    grantee_id: str
    scopes: list[InventoryAuthorizationCreateScopesItem]
    location_ids: list[str] | Unset = UNSET
    """ Your outlets; omit for all of them. """
    expires_at: datetime.datetime | Unset = UNSET
    note: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        grantee_id = self.grantee_id

        scopes = []
        for scopes_item_data in self.scopes:
            scopes_item: str = scopes_item_data
            scopes.append(scopes_item)

        location_ids: list[str] | Unset = UNSET
        if not isinstance(self.location_ids, Unset):
            location_ids = self.location_ids

        expires_at: str | Unset = UNSET
        if not isinstance(self.expires_at, Unset):
            expires_at = self.expires_at.isoformat()

        note = self.note

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "grantee_id": grantee_id,
                "scopes": scopes,
            }
        )
        if location_ids is not UNSET:
            field_dict["location_ids"] = location_ids
        if expires_at is not UNSET:
            field_dict["expires_at"] = expires_at
        if note is not UNSET:
            field_dict["note"] = note

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        grantee_id = d.pop("grantee_id")

        scopes = []
        _scopes = d.pop("scopes")
        for scopes_item_data in _scopes:
            scopes_item = check_inventory_authorization_create_scopes_item(
                scopes_item_data
            )

            scopes.append(scopes_item)

        location_ids = cast(list[str], d.pop("location_ids", UNSET))

        _expires_at = d.pop("expires_at", UNSET)
        expires_at: datetime.datetime | Unset
        if isinstance(_expires_at, Unset):
            expires_at = UNSET
        else:
            expires_at = datetime.datetime.fromisoformat(_expires_at)

        note = d.pop("note", UNSET)

        inventory_authorization_create = cls(
            grantee_id=grantee_id,
            scopes=scopes,
            location_ids=location_ids,
            expires_at=expires_at,
            note=note,
        )

        inventory_authorization_create.additional_properties = d
        return inventory_authorization_create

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
