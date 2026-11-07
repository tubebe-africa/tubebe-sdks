# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.package import Package, check_package
from ..models.purpose import Purpose, check_purpose
from ..models.trade_sharing_data_item_shared_by import (
    TradeSharingDataItemSharedBy,
    check_trade_sharing_data_item_shared_by,
)
from ..models.trade_sharing_data_item_status import (
    TradeSharingDataItemStatus,
    check_trade_sharing_data_item_status,
)

if TYPE_CHECKING:
    from ..models.directory_party import DirectoryParty
    from ..models.trade_sharing_data_item_access_log_item import (
        TradeSharingDataItemAccessLogItem,
    )
    from ..models.trade_sharing_data_item_grantee import TradeSharingDataItemGrantee


T = TypeVar("T", bound="TradeSharingDataItem")


@_attrs_define
class TradeSharingDataItem:
    grant_id: str
    shared_by: TradeSharingDataItemSharedBy
    grantor: DirectoryParty
    """ An organisation as a shared view shows it: registered business name and Trade Address only (directory data).
    A sole trader's name is withheld (name_withheld true). """
    grantee: TradeSharingDataItemGrantee
    purpose: Purpose
    scopes: list[Package]
    status: TradeSharingDataItemStatus
    granted_at: datetime.datetime
    expires_at: datetime.datetime
    revoked_at: datetime.datetime | None
    access_count: int
    last_accessed_at: datetime.datetime | None
    access_log: list[TradeSharingDataItemAccessLogItem]

    def to_dict(self) -> dict[str, Any]:
        grant_id = self.grant_id

        shared_by: str = self.shared_by

        grantor = self.grantor.to_dict()

        grantee = self.grantee.to_dict()

        purpose: str = self.purpose

        scopes = []
        for scopes_item_data in self.scopes:
            scopes_item: str = scopes_item_data
            scopes.append(scopes_item)

        status: str = self.status

        granted_at = self.granted_at.isoformat()

        expires_at = self.expires_at.isoformat()

        revoked_at: None | str
        if isinstance(self.revoked_at, datetime.datetime):
            revoked_at = self.revoked_at.isoformat()
        else:
            revoked_at = self.revoked_at

        access_count = self.access_count

        last_accessed_at: None | str
        if isinstance(self.last_accessed_at, datetime.datetime):
            last_accessed_at = self.last_accessed_at.isoformat()
        else:
            last_accessed_at = self.last_accessed_at

        access_log = []
        for access_log_item_data in self.access_log:
            access_log_item = access_log_item_data.to_dict()
            access_log.append(access_log_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "grant_id": grant_id,
                "shared_by": shared_by,
                "grantor": grantor,
                "grantee": grantee,
                "purpose": purpose,
                "scopes": scopes,
                "status": status,
                "granted_at": granted_at,
                "expires_at": expires_at,
                "revoked_at": revoked_at,
                "access_count": access_count,
                "last_accessed_at": last_accessed_at,
                "access_log": access_log,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.directory_party import DirectoryParty
        from ..models.trade_sharing_data_item_access_log_item import (
            TradeSharingDataItemAccessLogItem,
        )
        from ..models.trade_sharing_data_item_grantee import (
            TradeSharingDataItemGrantee,
        )

        d = dict(src_dict)
        grant_id = d.pop("grant_id")

        shared_by = check_trade_sharing_data_item_shared_by(d.pop("shared_by"))

        grantor = DirectoryParty.from_dict(d.pop("grantor"))

        grantee = TradeSharingDataItemGrantee.from_dict(d.pop("grantee"))

        purpose = check_purpose(d.pop("purpose"))

        scopes = []
        _scopes = d.pop("scopes")
        for scopes_item_data in _scopes:
            scopes_item = check_package(scopes_item_data)

            scopes.append(scopes_item)

        status = check_trade_sharing_data_item_status(d.pop("status"))

        granted_at = datetime.datetime.fromisoformat(d.pop("granted_at"))

        expires_at = datetime.datetime.fromisoformat(d.pop("expires_at"))

        def _parse_revoked_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                revoked_at_type_0 = datetime.datetime.fromisoformat(data)

                return revoked_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        revoked_at = _parse_revoked_at(d.pop("revoked_at"))

        access_count = d.pop("access_count")

        def _parse_last_accessed_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_accessed_at_type_0 = datetime.datetime.fromisoformat(data)

                return last_accessed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        last_accessed_at = _parse_last_accessed_at(d.pop("last_accessed_at"))

        access_log = []
        _access_log = d.pop("access_log")
        for access_log_item_data in _access_log:
            access_log_item = TradeSharingDataItemAccessLogItem.from_dict(
                access_log_item_data
            )

            access_log.append(access_log_item)

        trade_sharing_data_item = cls(
            grant_id=grant_id,
            shared_by=shared_by,
            grantor=grantor,
            grantee=grantee,
            purpose=purpose,
            scopes=scopes,
            status=status,
            granted_at=granted_at,
            expires_at=expires_at,
            revoked_at=revoked_at,
            access_count=access_count,
            last_accessed_at=last_accessed_at,
            access_log=access_log,
        )

        return trade_sharing_data_item
