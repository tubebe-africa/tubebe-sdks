# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.delivery_create_failure_reason import (
    DeliveryCreateFailureReason,
    check_delivery_create_failure_reason,
)
from ..models.delivery_create_status import (
    DeliveryCreateStatus,
    check_delivery_create_status,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.delivery_create_lines_item import DeliveryCreateLinesItem
    from ..models.proof_of_delivery import ProofOfDelivery


T = TypeVar("T", bound="DeliveryCreate")


@_attrs_define
class DeliveryCreate:
    shipment_id: str
    status: DeliveryCreateStatus
    proof: ProofOfDelivery
    """ Evidence captured at handover. At least one proof method is required; the consignee's delivery code (otp) is
    the strongest and the preferred one (DS-021). """
    delivered_at: datetime.datetime | Unset = UNSET
    lines: list[DeliveryCreateLinesItem] | Unset = UNSET
    failure_reason: DeliveryCreateFailureReason | Unset = UNSET
    notes: str | Unset = UNSET
    receiver_location_id: str | Unset = UNSET
    """ Where the goods were received, when not at the shipment's destination: one of the consignee's locations. The
    geofence is checked against it (G23). """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        shipment_id = self.shipment_id

        status: str = self.status

        proof = self.proof.to_dict()

        delivered_at: str | Unset = UNSET
        if not isinstance(self.delivered_at, Unset):
            delivered_at = self.delivered_at.isoformat()

        lines: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.lines, Unset):
            lines = []
            for lines_item_data in self.lines:
                lines_item = lines_item_data.to_dict()
                lines.append(lines_item)

        failure_reason: str | Unset = UNSET
        if not isinstance(self.failure_reason, Unset):
            failure_reason = self.failure_reason

        notes = self.notes

        receiver_location_id = self.receiver_location_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "shipment_id": shipment_id,
                "status": status,
                "proof": proof,
            }
        )
        if delivered_at is not UNSET:
            field_dict["delivered_at"] = delivered_at
        if lines is not UNSET:
            field_dict["lines"] = lines
        if failure_reason is not UNSET:
            field_dict["failure_reason"] = failure_reason
        if notes is not UNSET:
            field_dict["notes"] = notes
        if receiver_location_id is not UNSET:
            field_dict["receiver_location_id"] = receiver_location_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.delivery_create_lines_item import (
            DeliveryCreateLinesItem,
        )
        from ..models.proof_of_delivery import ProofOfDelivery

        d = dict(src_dict)
        shipment_id = d.pop("shipment_id")

        status = check_delivery_create_status(d.pop("status"))

        proof = ProofOfDelivery.from_dict(d.pop("proof"))

        _delivered_at = d.pop("delivered_at", UNSET)
        delivered_at: datetime.datetime | Unset
        if isinstance(_delivered_at, Unset):
            delivered_at = UNSET
        else:
            delivered_at = datetime.datetime.fromisoformat(_delivered_at)

        _lines = d.pop("lines", UNSET)
        lines: list[DeliveryCreateLinesItem] | Unset = UNSET
        if _lines is not UNSET:
            lines = []
            for lines_item_data in _lines:
                lines_item = DeliveryCreateLinesItem.from_dict(lines_item_data)

                lines.append(lines_item)

        _failure_reason = d.pop("failure_reason", UNSET)
        failure_reason: DeliveryCreateFailureReason | Unset
        if isinstance(_failure_reason, Unset):
            failure_reason = UNSET
        else:
            failure_reason = check_delivery_create_failure_reason(_failure_reason)

        notes = d.pop("notes", UNSET)

        receiver_location_id = d.pop("receiver_location_id", UNSET)

        delivery_create = cls(
            shipment_id=shipment_id,
            status=status,
            proof=proof,
            delivered_at=delivered_at,
            lines=lines,
            failure_reason=failure_reason,
            notes=notes,
            receiver_location_id=receiver_location_id,
        )

        delivery_create.additional_properties = d
        return delivery_create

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
