# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import (
    TYPE_CHECKING,
    Any,
    Literal,
    TypeVar,
    cast,
)

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.stock_authority_switch_from import (
    StockAuthoritySwitchFrom,
    check_stock_authority_switch_from,
)
from ..models.stock_authority_switch_status import (
    StockAuthoritySwitchStatus,
    check_stock_authority_switch_status,
)
from ..models.stock_authority_switch_to import (
    StockAuthoritySwitchTo,
    check_stock_authority_switch_to,
)

if TYPE_CHECKING:
    from ..models.drift_tolerance import DriftTolerance


T = TypeVar("T", bound="StockAuthoritySwitch")


@_attrs_define
class StockAuthoritySwitch:
    """A controlled change of an outlet's stock of record, never a field edit: from Tubebe's ledger to one named external
    system (a WMS or ERP connection), or back. While it is in progress (status switching) every stock write and every
    reservation at the outlet is refused (409 stock_authority_switching), the new authority records the opening
    balances, and an Admin completes it at or after effective_from: the opening balances become the ledger as opening
    counts (an inventory exception switch_opening_variance for each item that differs), the outlet's open reservations
    are released when authority leaves Tubebe, and the new mode takes effect. Aborting keeps the previous mode. Kept for
    good: the outlet's switch history is its audit.

    """

    id: str
    object_: Literal["stock_authority_switch"]
    location_id: str
    from_: StockAuthoritySwitchFrom
    to: StockAuthoritySwitchTo
    connection_id: None | str
    """ To external: the connection whose system becomes the stock of record. """
    staleness_threshold_minutes: int | None
    """ To external: how old the last successful sync may be before the balances are stale. """
    expected_sync_interval_minutes: int | None
    """ To external: how often the connection is expected to sync. """
    drift_tolerance: DriftTolerance | None
    effective_from: datetime.datetime
    """ The switch cannot be completed before it. """
    reason: str
    status: StockAuthoritySwitchStatus
    requested_by: str
    """ The person who requested it (their membership ID). """
    approved_by: None | str
    """ A second approver, when your organisation requires one; null otherwise. """
    opening_counts: int
    """ How many products have an opening balance. """
    items_without_opening_count: int
    """ While switching: stock items of the outlet with no opening balance yet (it cannot be completed until 0). """
    open_reservations: int
    """ While switching: active reservations at the outlet. """
    released_reservations: list[str]
    """ The reservations completion released (authority left Tubebe). """
    opening_variances: int
    """ How many items' opening balance differed from the previous ledger (each raised switch_opening_variance). """
    completed_by: None | str
    completed_at: datetime.datetime | None
    aborted_by: None | str
    aborted_at: datetime.datetime | None
    abort_reason: None | str
    created_at: datetime.datetime
    updated_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.drift_tolerance import DriftTolerance

        id = self.id

        object_ = self.object_

        location_id = self.location_id

        from_: str = self.from_

        to: str = self.to

        connection_id: None | str
        connection_id = self.connection_id

        staleness_threshold_minutes: int | None
        staleness_threshold_minutes = self.staleness_threshold_minutes

        expected_sync_interval_minutes: int | None
        expected_sync_interval_minutes = self.expected_sync_interval_minutes

        drift_tolerance: dict[str, Any] | None
        if isinstance(self.drift_tolerance, DriftTolerance):
            drift_tolerance = self.drift_tolerance.to_dict()
        else:
            drift_tolerance = self.drift_tolerance

        effective_from = self.effective_from.isoformat()

        reason = self.reason

        status: str = self.status

        requested_by = self.requested_by

        approved_by: None | str
        approved_by = self.approved_by

        opening_counts = self.opening_counts

        items_without_opening_count = self.items_without_opening_count

        open_reservations = self.open_reservations

        released_reservations = self.released_reservations

        opening_variances = self.opening_variances

        completed_by: None | str
        completed_by = self.completed_by

        completed_at: None | str
        if isinstance(self.completed_at, datetime.datetime):
            completed_at = self.completed_at.isoformat()
        else:
            completed_at = self.completed_at

        aborted_by: None | str
        aborted_by = self.aborted_by

        aborted_at: None | str
        if isinstance(self.aborted_at, datetime.datetime):
            aborted_at = self.aborted_at.isoformat()
        else:
            aborted_at = self.aborted_at

        abort_reason: None | str
        abort_reason = self.abort_reason

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "object": object_,
                "location_id": location_id,
                "from": from_,
                "to": to,
                "connection_id": connection_id,
                "staleness_threshold_minutes": staleness_threshold_minutes,
                "expected_sync_interval_minutes": expected_sync_interval_minutes,
                "drift_tolerance": drift_tolerance,
                "effective_from": effective_from,
                "reason": reason,
                "status": status,
                "requested_by": requested_by,
                "approved_by": approved_by,
                "opening_counts": opening_counts,
                "items_without_opening_count": items_without_opening_count,
                "open_reservations": open_reservations,
                "released_reservations": released_reservations,
                "opening_variances": opening_variances,
                "completed_by": completed_by,
                "completed_at": completed_at,
                "aborted_by": aborted_by,
                "aborted_at": aborted_at,
                "abort_reason": abort_reason,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.drift_tolerance import DriftTolerance

        d = dict(src_dict)
        id = d.pop("id")

        object_ = cast(Literal["stock_authority_switch"], d.pop("object"))
        if object_ != "stock_authority_switch":
            raise ValueError(
                f"object must match const 'stock_authority_switch', got '{object_}'"
            )

        location_id = d.pop("location_id")

        from_ = check_stock_authority_switch_from(d.pop("from"))

        to = check_stock_authority_switch_to(d.pop("to"))

        def _parse_connection_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        connection_id = _parse_connection_id(d.pop("connection_id"))

        def _parse_staleness_threshold_minutes(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        staleness_threshold_minutes = _parse_staleness_threshold_minutes(
            d.pop("staleness_threshold_minutes")
        )

        def _parse_expected_sync_interval_minutes(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        expected_sync_interval_minutes = _parse_expected_sync_interval_minutes(
            d.pop("expected_sync_interval_minutes")
        )

        def _parse_drift_tolerance(data: object) -> DriftTolerance | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                drift_tolerance_type_0 = DriftTolerance.from_dict(data)

                return drift_tolerance_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DriftTolerance | None, data)

        drift_tolerance = _parse_drift_tolerance(d.pop("drift_tolerance"))

        effective_from = datetime.datetime.fromisoformat(d.pop("effective_from"))

        reason = d.pop("reason")

        status = check_stock_authority_switch_status(d.pop("status"))

        requested_by = d.pop("requested_by")

        def _parse_approved_by(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        approved_by = _parse_approved_by(d.pop("approved_by"))

        opening_counts = d.pop("opening_counts")

        items_without_opening_count = d.pop("items_without_opening_count")

        open_reservations = d.pop("open_reservations")

        released_reservations = cast(list[str], d.pop("released_reservations"))

        opening_variances = d.pop("opening_variances")

        def _parse_completed_by(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        completed_by = _parse_completed_by(d.pop("completed_by"))

        def _parse_completed_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                completed_at_type_0 = datetime.datetime.fromisoformat(data)

                return completed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        completed_at = _parse_completed_at(d.pop("completed_at"))

        def _parse_aborted_by(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        aborted_by = _parse_aborted_by(d.pop("aborted_by"))

        def _parse_aborted_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                aborted_at_type_0 = datetime.datetime.fromisoformat(data)

                return aborted_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        aborted_at = _parse_aborted_at(d.pop("aborted_at"))

        def _parse_abort_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        abort_reason = _parse_abort_reason(d.pop("abort_reason"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        stock_authority_switch = cls(
            id=id,
            object_=object_,
            location_id=location_id,
            from_=from_,
            to=to,
            connection_id=connection_id,
            staleness_threshold_minutes=staleness_threshold_minutes,
            expected_sync_interval_minutes=expected_sync_interval_minutes,
            drift_tolerance=drift_tolerance,
            effective_from=effective_from,
            reason=reason,
            status=status,
            requested_by=requested_by,
            approved_by=approved_by,
            opening_counts=opening_counts,
            items_without_opening_count=items_without_opening_count,
            open_reservations=open_reservations,
            released_reservations=released_reservations,
            opening_variances=opening_variances,
            completed_by=completed_by,
            completed_at=completed_at,
            aborted_by=aborted_by,
            aborted_at=aborted_at,
            abort_reason=abort_reason,
            created_at=created_at,
            updated_at=updated_at,
        )

        stock_authority_switch.additional_properties = d
        return stock_authority_switch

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
