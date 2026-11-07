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

from ..models.inventory_authorization_scopes_item import (
    InventoryAuthorizationScopesItem,
    check_inventory_authorization_scopes_item,
)
from ..models.inventory_authorization_status import (
    InventoryAuthorizationStatus,
    check_inventory_authorization_status,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="InventoryAuthorization")


@_attrs_define
class InventoryAuthorization:
    """A retailer's explicit, scoped, revocable permission for one supplier to see the stock of that supplier's own
    products at chosen outlets (DS-152). Sales, movements, reservations, prices, customers and other suppliers' products
    are never shared. Only the retailer (grantor) grants and revokes; the supplier (grantee) can read it.

    """

    id: str
    object_: Literal["inventory_authorization"]
    grantor_id: str
    """ The retailer whose stock is shared. """
    grantee_id: str
    """ The supplier. """
    scopes: list[InventoryAuthorizationScopesItem]
    """ stock_levels: GET /inventory/shared-stock. reorder_signals: shared_stock.below_reorder_point events. """
    location_ids: list[str]
    """ The outlets covered; empty means every outlet. """
    status: InventoryAuthorizationStatus
    created_at: datetime.datetime
    updated_at: datetime.datetime
    expires_at: datetime.datetime | Unset = UNSET
    note: str | Unset = UNSET
    revoked_at: datetime.datetime | Unset = UNSET
    revocation_reason: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        object_ = self.object_

        grantor_id = self.grantor_id

        grantee_id = self.grantee_id

        scopes = []
        for scopes_item_data in self.scopes:
            scopes_item: str = scopes_item_data
            scopes.append(scopes_item)

        location_ids = self.location_ids

        status: str = self.status

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        expires_at: str | Unset = UNSET
        if not isinstance(self.expires_at, Unset):
            expires_at = self.expires_at.isoformat()

        note = self.note

        revoked_at: str | Unset = UNSET
        if not isinstance(self.revoked_at, Unset):
            revoked_at = self.revoked_at.isoformat()

        revocation_reason = self.revocation_reason

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "object": object_,
                "grantor_id": grantor_id,
                "grantee_id": grantee_id,
                "scopes": scopes,
                "location_ids": location_ids,
                "status": status,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )
        if expires_at is not UNSET:
            field_dict["expires_at"] = expires_at
        if note is not UNSET:
            field_dict["note"] = note
        if revoked_at is not UNSET:
            field_dict["revoked_at"] = revoked_at
        if revocation_reason is not UNSET:
            field_dict["revocation_reason"] = revocation_reason

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        object_ = cast(Literal["inventory_authorization"], d.pop("object"))
        if object_ != "inventory_authorization":
            raise ValueError(
                f"object must match const 'inventory_authorization', got '{object_}'"
            )

        grantor_id = d.pop("grantor_id")

        grantee_id = d.pop("grantee_id")

        scopes = []
        _scopes = d.pop("scopes")
        for scopes_item_data in _scopes:
            scopes_item = check_inventory_authorization_scopes_item(scopes_item_data)

            scopes.append(scopes_item)

        location_ids = cast(list[str], d.pop("location_ids"))

        status = check_inventory_authorization_status(d.pop("status"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        _expires_at = d.pop("expires_at", UNSET)
        expires_at: datetime.datetime | Unset
        if isinstance(_expires_at, Unset):
            expires_at = UNSET
        else:
            expires_at = datetime.datetime.fromisoformat(_expires_at)

        note = d.pop("note", UNSET)

        _revoked_at = d.pop("revoked_at", UNSET)
        revoked_at: datetime.datetime | Unset
        if isinstance(_revoked_at, Unset):
            revoked_at = UNSET
        else:
            revoked_at = datetime.datetime.fromisoformat(_revoked_at)

        revocation_reason = d.pop("revocation_reason", UNSET)

        inventory_authorization = cls(
            id=id,
            object_=object_,
            grantor_id=grantor_id,
            grantee_id=grantee_id,
            scopes=scopes,
            location_ids=location_ids,
            status=status,
            created_at=created_at,
            updated_at=updated_at,
            expires_at=expires_at,
            note=note,
            revoked_at=revoked_at,
            revocation_reason=revocation_reason,
        )

        inventory_authorization.additional_properties = d
        return inventory_authorization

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
