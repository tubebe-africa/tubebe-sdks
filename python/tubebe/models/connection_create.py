# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.connection_create_system_type import (
    ConnectionCreateSystemType,
    check_connection_create_system_type,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="ConnectionCreate")


@_attrs_define
class ConnectionCreate:
    """No credential of the external system is accepted here (a field such as credentials is refused as unknown_field)."""

    system_type: ConnectionCreateSystemType
    vendor: str
    display_name: str
    partner_listing_id: None | str | Unset = UNSET
    """ Optional: the listing of the certified or published partner app that connects this system (a partner app
    creating the connection for a business names its own listing). An unknown, unpublished or archived listing is
    422 unknown_listing on this field. """
    connector: str | Unset = UNSET
    """ Optional: the catalogued connector it runs (422 unknown_connector). Its system type must be the connection's
    (422 must_match_connector on system_type). """
    connector_version: str | Unset = UNSET
    """ With connector: an exact version, or latest (the default): the newest stable version that is neither
    deprecated nor expired, resolved now. 422 unknown_version, version_expired, no_current_version or
    needs_connector. """

    def to_dict(self) -> dict[str, Any]:
        system_type: str = self.system_type

        vendor = self.vendor

        display_name = self.display_name

        partner_listing_id: None | str | Unset
        if isinstance(self.partner_listing_id, Unset):
            partner_listing_id = UNSET
        else:
            partner_listing_id = self.partner_listing_id

        connector = self.connector

        connector_version = self.connector_version

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "system_type": system_type,
                "vendor": vendor,
                "display_name": display_name,
            }
        )
        if partner_listing_id is not UNSET:
            field_dict["partner_listing_id"] = partner_listing_id
        if connector is not UNSET:
            field_dict["connector"] = connector
        if connector_version is not UNSET:
            field_dict["connector_version"] = connector_version

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        system_type = check_connection_create_system_type(d.pop("system_type"))

        vendor = d.pop("vendor")

        display_name = d.pop("display_name")

        def _parse_partner_listing_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        partner_listing_id = _parse_partner_listing_id(
            d.pop("partner_listing_id", UNSET)
        )

        connector = d.pop("connector", UNSET)

        connector_version = d.pop("connector_version", UNSET)

        connection_create = cls(
            system_type=system_type,
            vendor=vendor,
            display_name=display_name,
            partner_listing_id=partner_listing_id,
            connector=connector,
            connector_version=connector_version,
        )

        return connection_create
