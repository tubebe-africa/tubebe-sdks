# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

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

if TYPE_CHECKING:
    from ..models.credential_ref_input import CredentialRefInput


T = TypeVar("T", bound="ConnectionUpdate")


@_attrs_define
class ConnectionUpdate:
    """Rename it, pause or resume it, record its last sync (last_sync_at and last_sync_status together), set or clear
    (null) its partner listing, or set or clear (null) its credential reference. A disabled connection is never changed
    (409 invalid_state).

    """

    vendor: str | Unset = UNSET
    display_name: str | Unset = UNSET
    status: ConnectionUpdateStatus | Unset = UNSET
    """ While connect_idle_pause_enabled is on (idle_pause shown): active on a connection Tubebe paused for
    inactivity is an Admin's, signed in as a person (403 person_required or role_not_permitted), as POST
    /connections/{id}/resume. """
    last_sync_at: datetime.datetime | Unset = UNSET
    """ Not more than 5 minutes in the future. """
    last_sync_status: ConnectionUpdateLastSyncStatus | Unset = UNSET
    partner_listing_id: None | str | Unset = UNSET
    """ A listing sets it (the same rules as on create: 422 unknown_listing for an unknown, unpublished or archived
    listing); null clears it. """
    last_sync_latency_ms: int | Unset = UNSET
    """ With last_sync_at: how long that sync took. Every reported sync is kept 90 days and measured (GET
    /connections/{id}/capabilities). """
    last_sync_documents: int | Unset = UNSET
    """ With last_sync_at: how many documents that sync pass handled. Above 0 it is activity for the connection's
    dormancy (idle_pause). """
    connector: str | Unset = UNSET
    """ Pin a catalogued connector on a connection that names none; once named it never changes (422 immutable). """
    connector_version: str | Unset = UNSET
    """ An explicit upgrade (or downgrade): an exact version, or latest resolved now. """
    credential_ref: CredentialRefInput | None | Unset = UNSET
    """ Set where the connector keeps the external system's credential (replacing the reference), or clear it
    (null). """

    def to_dict(self) -> dict[str, Any]:
        from ..models.credential_ref_input import CredentialRefInput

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

        last_sync_latency_ms = self.last_sync_latency_ms

        last_sync_documents = self.last_sync_documents

        connector = self.connector

        connector_version = self.connector_version

        credential_ref: dict[str, Any] | None | Unset
        if isinstance(self.credential_ref, Unset):
            credential_ref = UNSET
        elif isinstance(self.credential_ref, CredentialRefInput):
            credential_ref = self.credential_ref.to_dict()
        else:
            credential_ref = self.credential_ref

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
        if last_sync_latency_ms is not UNSET:
            field_dict["last_sync_latency_ms"] = last_sync_latency_ms
        if last_sync_documents is not UNSET:
            field_dict["last_sync_documents"] = last_sync_documents
        if connector is not UNSET:
            field_dict["connector"] = connector
        if connector_version is not UNSET:
            field_dict["connector_version"] = connector_version
        if credential_ref is not UNSET:
            field_dict["credential_ref"] = credential_ref

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.credential_ref_input import CredentialRefInput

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

        last_sync_latency_ms = d.pop("last_sync_latency_ms", UNSET)

        last_sync_documents = d.pop("last_sync_documents", UNSET)

        connector = d.pop("connector", UNSET)

        connector_version = d.pop("connector_version", UNSET)

        def _parse_credential_ref(data: object) -> CredentialRefInput | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                credential_ref_type_0 = CredentialRefInput.from_dict(data)

                return credential_ref_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CredentialRefInput | None | Unset, data)

        credential_ref = _parse_credential_ref(d.pop("credential_ref", UNSET))

        connection_update = cls(
            vendor=vendor,
            display_name=display_name,
            status=status,
            last_sync_at=last_sync_at,
            last_sync_status=last_sync_status,
            partner_listing_id=partner_listing_id,
            last_sync_latency_ms=last_sync_latency_ms,
            last_sync_documents=last_sync_documents,
            connector=connector,
            connector_version=connector_version,
            credential_ref=credential_ref,
        )

        return connection_update
