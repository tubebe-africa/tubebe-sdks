# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.connection_update_last_sync_status import (
    ConnectionUpdateLastSyncStatus,
    check_connection_update_last_sync_status,
)
from ..models.connection_update_status import (
    ConnectionUpdateStatus,
    check_connection_update_status,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="ConnectionUpdate")


@_attrs_define
class ConnectionUpdate:
    """Rename it, pause or resume it, record its last sync (last_sync_at and last_sync_status together), or set or clear
    (null) its partner listing. A disabled connection is never changed (409 invalid_state).

    """

    vendor: str | Unset = UNSET
    display_name: str | Unset = UNSET
    status: ConnectionUpdateStatus | Unset = UNSET
    last_sync_at: datetime.datetime | Unset = UNSET
    """ Not more than 5 minutes in the future. """
    last_sync_status: ConnectionUpdateLastSyncStatus | Unset = UNSET
    partner_listing_id: None | str | Unset = UNSET
    """ A listing sets it (the same rules as on create: 422 unknown_listing for an unknown, unpublished or archived
    listing); null clears it. """

    def to_dict(self) -> dict[str, Any]:
        vendor = self.vendor

        display_name = self.display_name

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status

        last_sync_at: str | Unset = UNSET
        if not isinstance(self.last_sync_at, Unset):
            last_sync_at = self.last_sync_at.isoformat()

        last_sync_status: str | Unset = UNSET
        if not isinstance(self.last_sync_status, Unset):
            last_sync_status = self.last_sync_status

        partner_listing_id: None | str | Unset
        if isinstance(self.partner_listing_id, Unset):
            partner_listing_id = UNSET
        else:
            partner_listing_id = self.partner_listing_id

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if vendor is not UNSET:
            field_dict["vendor"] = vendor
        if display_name is not UNSET:
            field_dict["display_name"] = display_name
        if status is not UNSET:
            field_dict["status"] = status
        if last_sync_at is not UNSET:
            field_dict["last_sync_at"] = last_sync_at
        if last_sync_status is not UNSET:
            field_dict["last_sync_status"] = last_sync_status
        if partner_listing_id is not UNSET:
            field_dict["partner_listing_id"] = partner_listing_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        vendor = d.pop("vendor", UNSET)

        display_name = d.pop("display_name", UNSET)

        _status = d.pop("status", UNSET)
        status: ConnectionUpdateStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = check_connection_update_status(_status)

        _last_sync_at = d.pop("last_sync_at", UNSET)
        last_sync_at: datetime.datetime | Unset
        if isinstance(_last_sync_at, Unset):
            last_sync_at = UNSET
        else:
            last_sync_at = datetime.datetime.fromisoformat(_last_sync_at)

        _last_sync_status = d.pop("last_sync_status", UNSET)
        last_sync_status: ConnectionUpdateLastSyncStatus | Unset
        if isinstance(_last_sync_status, Unset):
            last_sync_status = UNSET
        else:
            last_sync_status = check_connection_update_last_sync_status(
                _last_sync_status
            )

        def _parse_partner_listing_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        partner_listing_id = _parse_partner_listing_id(
            d.pop("partner_listing_id", UNSET)
        )

        connection_update = cls(
            vendor=vendor,
            display_name=display_name,
            status=status,
            last_sync_at=last_sync_at,
            last_sync_status=last_sync_status,
            partner_listing_id=partner_listing_id,
        )

        return connection_update
