# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.location_stock_sync_freshness import (
    LocationStockSyncFreshness,
    check_location_stock_sync_freshness,
)

if TYPE_CHECKING:
    from ..models.location_stock_sync_last_error_type_0 import (
        LocationStockSyncLastErrorType0,
    )


T = TypeVar("T", bound="LocationStockSync")


@_attrs_define
class LocationStockSync:
    """How fresh an external outlet's balances are (present only when its stock of record is external). Stale balances are
    never shown as available stock.

    """

    last_synced_at: datetime.datetime | None
    """ The last successful sync from the connection: a stock write through it, or a sync it reported as succeeded.
    """
    last_error: LocationStockSyncLastErrorType0 | None
    stale: bool
    """ true unless freshness is synced. """
    freshness: LocationStockSyncFreshness
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.location_stock_sync_last_error_type_0 import (
            LocationStockSyncLastErrorType0,
        )

        last_synced_at: None | str
        if isinstance(self.last_synced_at, datetime.datetime):
            last_synced_at = self.last_synced_at.isoformat()
        else:
            last_synced_at = self.last_synced_at

        last_error: dict[str, Any] | None
        if isinstance(self.last_error, LocationStockSyncLastErrorType0):
            last_error = self.last_error.to_dict()
        else:
            last_error = self.last_error

        stale = self.stale

        freshness: str = self.freshness

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "last_synced_at": last_synced_at,
                "last_error": last_error,
                "stale": stale,
                "freshness": freshness,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.location_stock_sync_last_error_type_0 import (
            LocationStockSyncLastErrorType0,
        )

        d = dict(src_dict)

        def _parse_last_synced_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_synced_at_type_0 = datetime.datetime.fromisoformat(data)

                return last_synced_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        last_synced_at = _parse_last_synced_at(d.pop("last_synced_at"))

        def _parse_last_error(data: object) -> LocationStockSyncLastErrorType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                last_error_type_0 = LocationStockSyncLastErrorType0.from_dict(data)

                return last_error_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(LocationStockSyncLastErrorType0 | None, data)

        last_error = _parse_last_error(d.pop("last_error"))

        stale = d.pop("stale")

        freshness = check_location_stock_sync_freshness(d.pop("freshness"))

        location_stock_sync = cls(
            last_synced_at=last_synced_at,
            last_error=last_error,
            stale=stale,
            freshness=freshness,
        )

        location_stock_sync.additional_properties = d
        return location_stock_sync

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
