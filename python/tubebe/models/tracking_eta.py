# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.tracking_eta_basis import TrackingETABasis, check_tracking_eta_basis

T = TypeVar("T", bound="TrackingETA")


@_attrs_define
class TrackingETA:
    """An arrival estimate, labelled as one. live is recomputed on every read from the position, the tracking view's
    eta_basis says how (road_route, the road route's duration from Tubebe's own routing service scaled by the driver's
    observed progress, ±15 % and at least ±7 minutes; straight_line, the straight-line distance × 1.3 at the recent
    speed clamped to 15-60 km/h, 25 km/h without one, ±25 % and at least ±10 minutes, used whenever the road route is
    unavailable); carrier is the shipment's own estimate. No traffic or machine-learning claim.

    """

    earliest: datetime.datetime
    latest: datetime.datetime
    basis: TrackingETABasis
    estimate: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        earliest = self.earliest.isoformat()

        latest = self.latest.isoformat()

        basis: str = self.basis

        estimate = self.estimate

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "earliest": earliest,
                "latest": latest,
                "basis": basis,
                "estimate": estimate,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        earliest = datetime.datetime.fromisoformat(d.pop("earliest"))

        latest = datetime.datetime.fromisoformat(d.pop("latest"))

        basis = check_tracking_eta_basis(d.pop("basis"))

        estimate = d.pop("estimate")

        tracking_eta = cls(
            earliest=earliest,
            latest=latest,
            basis=basis,
            estimate=estimate,
        )

        tracking_eta.additional_properties = d
        return tracking_eta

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
