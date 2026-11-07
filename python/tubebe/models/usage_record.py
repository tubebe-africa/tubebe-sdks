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

from ..types import UNSET, Unset

T = TypeVar("T", bound="UsageRecord")


@_attrs_define
class UsageRecord:
    id: str
    object_: Literal["usage_record"]
    meter: str
    event_id: str
    """ The event that recorded the milestone (GET /events/{id}). """
    subject: str
    """ The object it concerns (order, shipment, delivery, invoice). """
    quantity: str
    environment: str
    occurred_at: datetime.datetime
    trade_ids: list[str] | Unset = UNSET
    """ The trades the milestone belongs to (DS-156). """
    billing_exempt: bool | Unset = UNSET
    """ The record falls inside one of your billing-exemption periods: measured and reconciled, never billed. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        object_ = self.object_

        meter = self.meter

        event_id = self.event_id

        subject = self.subject

        quantity = self.quantity

        environment = self.environment

        occurred_at = self.occurred_at.isoformat()

        trade_ids: list[str] | Unset = UNSET
        if not isinstance(self.trade_ids, Unset):
            trade_ids = self.trade_ids

        billing_exempt = self.billing_exempt

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "object": object_,
                "meter": meter,
                "event_id": event_id,
                "subject": subject,
                "quantity": quantity,
                "environment": environment,
                "occurred_at": occurred_at,
            }
        )
        if trade_ids is not UNSET:
            field_dict["trade_ids"] = trade_ids
        if billing_exempt is not UNSET:
            field_dict["billing_exempt"] = billing_exempt

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        object_ = cast(Literal["usage_record"], d.pop("object"))
        if object_ != "usage_record":
            raise ValueError(f"object must match const 'usage_record', got '{object_}'")

        meter = d.pop("meter")

        event_id = d.pop("event_id")

        subject = d.pop("subject")

        quantity = d.pop("quantity")

        environment = d.pop("environment")

        occurred_at = datetime.datetime.fromisoformat(d.pop("occurred_at"))

        trade_ids = cast(list[str], d.pop("trade_ids", UNSET))

        billing_exempt = d.pop("billing_exempt", UNSET)

        usage_record = cls(
            id=id,
            object_=object_,
            meter=meter,
            event_id=event_id,
            subject=subject,
            quantity=quantity,
            environment=environment,
            occurred_at=occurred_at,
            trade_ids=trade_ids,
            billing_exempt=billing_exempt,
        )

        usage_record.additional_properties = d
        return usage_record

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
