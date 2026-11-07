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

T = TypeVar("T", bound="HandoverReadingResult")


@_attrs_define
class HandoverReadingResult:
    object_: Literal["handover_reading"]
    shipment_id: str
    measured_at: datetime.datetime
    temperature_celsius: str
    accepted: bool
    duplicate: bool
    alerts_opened: int
    consignment_id: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_

        shipment_id = self.shipment_id

        measured_at = self.measured_at.isoformat()

        temperature_celsius = self.temperature_celsius

        accepted = self.accepted

        duplicate = self.duplicate

        alerts_opened = self.alerts_opened

        consignment_id: None | str | Unset
        if isinstance(self.consignment_id, Unset):
            consignment_id = UNSET
        else:
            consignment_id = self.consignment_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "shipment_id": shipment_id,
                "measured_at": measured_at,
                "temperature_celsius": temperature_celsius,
                "accepted": accepted,
                "duplicate": duplicate,
                "alerts_opened": alerts_opened,
            }
        )
        if consignment_id is not UNSET:
            field_dict["consignment_id"] = consignment_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        object_ = cast(Literal["handover_reading"], d.pop("object"))
        if object_ != "handover_reading":
            raise ValueError(
                f"object must match const 'handover_reading', got '{object_}'"
            )

        shipment_id = d.pop("shipment_id")

        measured_at = datetime.datetime.fromisoformat(d.pop("measured_at"))

        temperature_celsius = d.pop("temperature_celsius")

        accepted = d.pop("accepted")

        duplicate = d.pop("duplicate")

        alerts_opened = d.pop("alerts_opened")

        def _parse_consignment_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        consignment_id = _parse_consignment_id(d.pop("consignment_id", UNSET))

        handover_reading_result = cls(
            object_=object_,
            shipment_id=shipment_id,
            measured_at=measured_at,
            temperature_celsius=temperature_celsius,
            accepted=accepted,
            duplicate=duplicate,
            alerts_opened=alerts_opened,
            consignment_id=consignment_id,
        )

        handover_reading_result.additional_properties = d
        return handover_reading_result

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
