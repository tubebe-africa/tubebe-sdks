# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.funnel_event_device_class import (
    FunnelEventDeviceClass,
    check_funnel_event_device_class,
)
from ..models.funnel_event_event import FunnelEventEvent, check_funnel_event_event
from ..models.funnel_event_form import FunnelEventForm, check_funnel_event_form
from ..types import UNSET, Unset

T = TypeVar("T", bound="FunnelEvent")


@_attrs_define
class FunnelEvent:
    """One step of a public form, counted into a daily aggregate (form, event, step, track, device class, UTC day). No
    identifier of any kind is accepted or stored: no reference, session, cookie, IP address or user agent.

    """

    form: FunnelEventForm
    event: FunnelEventEvent
    """ partner_application: viewed, track_selected, application_started, step_completed, submitted. network_join:
    viewed, started, role_selected, step_completed, recommendation_shown, submitted. """
    step: int | Unset = UNSET
    """ Required with step_completed; refused with any other event. """
    track: str | Unset = UNSET
    """ The bucket: a PartnerTrack for partner_application; a Join role for network_join (manufacturer, producer,
    consolidator, distributor, wholesaler, retailer, exporter, importer, freight_forwarder, warehouse,
    transport_3pl, bank_lender, insurer, regulator, government, trade_body, auditor, other). """
    device_class: FunnelEventDeviceClass | Unset = UNSET
    """ Sent by the page; never derived from the user agent. Default unknown. """

    def to_dict(self) -> dict[str, Any]:
        form: str = self.form

        event: str = self.event

        step = self.step

        track = self.track

        device_class: str | Unset = UNSET
        if not isinstance(self.device_class, Unset):
            device_class = self.device_class

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "form": form,
                "event": event,
            }
        )
        if step is not UNSET:
            field_dict["step"] = step
        if track is not UNSET:
            field_dict["track"] = track
        if device_class is not UNSET:
            field_dict["device_class"] = device_class

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        form = check_funnel_event_form(d.pop("form"))

        event = check_funnel_event_event(d.pop("event"))

        step = d.pop("step", UNSET)

        track = d.pop("track", UNSET)

        _device_class = d.pop("device_class", UNSET)
        device_class: FunnelEventDeviceClass | Unset
        if isinstance(_device_class, Unset):
            device_class = UNSET
        else:
            device_class = check_funnel_event_device_class(_device_class)

        funnel_event = cls(
            form=form,
            event=event,
            step=step,
            track=track,
            device_class=device_class,
        )

        return funnel_event
