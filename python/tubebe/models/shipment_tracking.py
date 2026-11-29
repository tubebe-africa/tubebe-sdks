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

from ..models.shipment_tracking_eta_basis import (
    ShipmentTrackingEtaBasis,
    check_shipment_tracking_eta_basis,
)
from ..models.shipment_tracking_freshness import (
    ShipmentTrackingFreshness,
    check_shipment_tracking_freshness,
)
from ..models.shipment_tracking_position_withheld_reason import (
    ShipmentTrackingPositionWithheldReason,
    check_shipment_tracking_position_withheld_reason,
)
from ..models.shipment_tracking_precision import (
    ShipmentTrackingPrecision,
    check_shipment_tracking_precision,
)
from ..models.shipment_tracking_sharing import (
    ShipmentTrackingSharing,
    check_shipment_tracking_sharing,
)
from ..models.shipment_tracking_status import (
    ShipmentTrackingStatus,
    check_shipment_tracking_status,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.tracking_eta import TrackingETA
    from ..models.tracking_milestone import TrackingMilestone
    from ..models.tracking_position import TrackingPosition
    from ..models.tracking_session import TrackingSession


T = TypeVar("T", bound="ShipmentTracking")


@_attrs_define
class ShipmentTracking:
    """A shipment's tracking as the caller may see it, decided on every read (never cached). Position policy: the carrier
    and the shipper see a precise position during an open, shared session; the consignee only in the approach window (an
    ETA within 30 minutes or within 10 km of the destination; a destination without coordinates is never in it); anyone
    else never. A suspect sample, or one older than 5 minutes, is never returned: its age is. Positions are first party
    only in v1: a position is returned only to Tubebe's own clients (the Workspace, Tubebe Driver and Tubebe's WhatsApp
    and Telegram channels). A third-party app, API key, connector or AI agent gets the same view with precision none, no
    position and position_withheld_reason third_party_client.

    """

    object_: Literal["shipment_tracking"]
    shipment_id: str
    status: ShipmentTrackingStatus
    sharing: ShipmentTrackingSharing
    """ Whether the carrier shares live positions for this shipment (its setting and the shipment's switch). """
    milestones: list[TrackingMilestone]
    """ Booked, dispatched, every tracking report, then delivered or cancelled, oldest first. """
    freshness: ShipmentTrackingFreshness
    """ live up to 60 s, recent up to 5 minutes, stale up to 30 minutes, then offline; not_shared while the carrier
    does not share; completed once the session or the shipment ended. """
    precision: ShipmentTrackingPrecision
    session: TrackingSession | Unset = UNSET
    """ A live tracking session of a shipment (Start delivery to its end) as every party sees it: its route summary,
    never a position, and not who drives. Ends at proof of delivery (delivered, failed), Stop (stopped),
    cancellation (cancelled), the carrier switching sharing off (sharing_off) or 12 hours after it started
    (expired). """
    eta: TrackingETA | Unset = UNSET
    """ An arrival estimate, labelled as one. live is recomputed on every read from the position, the tracking
    view's eta_basis says how (road_route, the road route's duration from Tubebe's own routing service scaled by the
    driver's observed progress, ±15 % and at least ±7 minutes; straight_line, the straight-line distance × 1.3 at
    the recent speed clamped to 15-60 km/h, 25 km/h without one, ±25 % and at least ±10 minutes, used whenever the
    road route is unavailable); carrier is the shipment's own estimate. No traffic or machine-learning claim. """
    eta_basis: ShipmentTrackingEtaBasis | Unset = UNSET
    """ How eta was worked out, present with eta: road_route (from the position along the road route of Tubebe's own
    routing service, scaled by the driver's observed progress; window ±15 %, at least ±7 minutes), straight_line
    (from the position by the straight-line rule, whenever the road route is unavailable; window ±25 %, at least ±10
    minutes) or carrier (the shipment's own estimate, eta.basis carrier). The consignee's approach window uses the
    road distance and estimate with road_route. """
    last_updated_at: datetime.datetime | Unset = UNSET
    """ The latest plausible sample's time. """
    last_update_age_seconds: int | Unset = UNSET
    position: TrackingPosition | Unset = UNSET
    """ The driver's latest plausible position, shown only as the visibility policy allows. A driver's position is
    sensitive personal data. """
    remaining_distance_m: int | Unset = UNSET
    """ The road distance in metres from position to the destination (eta_basis road_route). Position-derived, so
    first party only like position: present only beside a position (Tubebe's own clients, as the visibility policy
    allows), never to a third-party app, API key, connector or AI agent. Sensitive personal data: never store, log
    or forward it. """
    position_withheld_reason: ShipmentTrackingPositionWithheldReason | Unset = UNSET
    """ Why this caller never sees a position, whatever the policy: third_party_client, the credential is not one of
    Tubebe's own clients (live position is first party only in v1). Absent for Tubebe's own clients. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_

        shipment_id = self.shipment_id

        status: str = self.status

        sharing: str = self.sharing

        milestones = []
        for milestones_item_data in self.milestones:
            milestones_item = milestones_item_data.to_dict()
            milestones.append(milestones_item)

        freshness: str = self.freshness

        precision: str = self.precision

        session: dict[str, Any] | Unset = UNSET
        if not isinstance(self.session, Unset):
            session = self.session.to_dict()

        eta: dict[str, Any] | Unset = UNSET
        if not isinstance(self.eta, Unset):
            eta = self.eta.to_dict()

        eta_basis: str | Unset = UNSET
        if not isinstance(self.eta_basis, Unset):
            eta_basis = self.eta_basis

        last_updated_at: str | Unset = UNSET
        if not isinstance(self.last_updated_at, Unset):
            last_updated_at = self.last_updated_at.isoformat()

        last_update_age_seconds = self.last_update_age_seconds

        position: dict[str, Any] | Unset = UNSET
        if not isinstance(self.position, Unset):
            position = self.position.to_dict()

        remaining_distance_m = self.remaining_distance_m

        position_withheld_reason: str | Unset = UNSET
        if not isinstance(self.position_withheld_reason, Unset):
            position_withheld_reason = self.position_withheld_reason

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "shipment_id": shipment_id,
                "status": status,
                "sharing": sharing,
                "milestones": milestones,
                "freshness": freshness,
                "precision": precision,
            }
        )
        if session is not UNSET:
            field_dict["session"] = session
        if eta is not UNSET:
            field_dict["eta"] = eta
        if eta_basis is not UNSET:
            field_dict["eta_basis"] = eta_basis
        if last_updated_at is not UNSET:
            field_dict["last_updated_at"] = last_updated_at
        if last_update_age_seconds is not UNSET:
            field_dict["last_update_age_seconds"] = last_update_age_seconds
        if position is not UNSET:
            field_dict["position"] = position
        if remaining_distance_m is not UNSET:
            field_dict["remaining_distance_m"] = remaining_distance_m
        if position_withheld_reason is not UNSET:
            field_dict["position_withheld_reason"] = position_withheld_reason

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.tracking_eta import TrackingETA
        from ..models.tracking_milestone import TrackingMilestone
        from ..models.tracking_position import TrackingPosition
        from ..models.tracking_session import TrackingSession

        d = dict(src_dict)
        object_ = cast(Literal["shipment_tracking"], d.pop("object"))
        if object_ != "shipment_tracking":
            raise ValueError(
                f"object must match const 'shipment_tracking', got '{object_}'"
            )

        shipment_id = d.pop("shipment_id")

        status = check_shipment_tracking_status(d.pop("status"))

        sharing = check_shipment_tracking_sharing(d.pop("sharing"))

        milestones = []
        _milestones = d.pop("milestones")
        for milestones_item_data in _milestones:
            milestones_item = TrackingMilestone.from_dict(milestones_item_data)

            milestones.append(milestones_item)

        freshness = check_shipment_tracking_freshness(d.pop("freshness"))

        precision = check_shipment_tracking_precision(d.pop("precision"))

        _session = d.pop("session", UNSET)
        session: TrackingSession | Unset
        if isinstance(_session, Unset):
            session = UNSET
        else:
            session = TrackingSession.from_dict(_session)

        _eta = d.pop("eta", UNSET)
        eta: TrackingETA | Unset
        if isinstance(_eta, Unset):
            eta = UNSET
        else:
            eta = TrackingETA.from_dict(_eta)

        _eta_basis = d.pop("eta_basis", UNSET)
        eta_basis: ShipmentTrackingEtaBasis | Unset
        if isinstance(_eta_basis, Unset):
            eta_basis = UNSET
        else:
            eta_basis = check_shipment_tracking_eta_basis(_eta_basis)

        _last_updated_at = d.pop("last_updated_at", UNSET)
        last_updated_at: datetime.datetime | Unset
        if isinstance(_last_updated_at, Unset):
            last_updated_at = UNSET
        else:
            last_updated_at = datetime.datetime.fromisoformat(_last_updated_at)

        last_update_age_seconds = d.pop("last_update_age_seconds", UNSET)

        _position = d.pop("position", UNSET)
        position: TrackingPosition | Unset
        if isinstance(_position, Unset):
            position = UNSET
        else:
            position = TrackingPosition.from_dict(_position)

        remaining_distance_m = d.pop("remaining_distance_m", UNSET)

        _position_withheld_reason = d.pop("position_withheld_reason", UNSET)
        position_withheld_reason: ShipmentTrackingPositionWithheldReason | Unset
        if isinstance(_position_withheld_reason, Unset):
            position_withheld_reason = UNSET
        else:
            position_withheld_reason = check_shipment_tracking_position_withheld_reason(
                _position_withheld_reason
            )

        shipment_tracking = cls(
            object_=object_,
            shipment_id=shipment_id,
            status=status,
            sharing=sharing,
            milestones=milestones,
            freshness=freshness,
            precision=precision,
            session=session,
            eta=eta,
            eta_basis=eta_basis,
            last_updated_at=last_updated_at,
            last_update_age_seconds=last_update_age_seconds,
            position=position,
            remaining_distance_m=remaining_distance_m,
            position_withheld_reason=position_withheld_reason,
        )

        shipment_tracking.additional_properties = d
        return shipment_tracking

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
