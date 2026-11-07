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

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.rejection import Rejection


T = TypeVar("T", bound="Commissioning")


@_attrs_define
class Commissioning:
    """Serials of one pool bound at the packaging line to a batch and expiry; only then do they verify as valid. Each
    requested serial is commissioned or listed in rejected with the reason.

    """

    id: str
    object_: Literal["commissioning"]
    serial_pool_id: str
    gtin: str
    batch: str
    """ A GS1 AI (10) or (21) value: 1 to 20 characters of GS1 AI encodable character set 82. """
    expiry: datetime.date
    operation_id: str
    requested: int
    commissioned: int
    rejected: list[Rejection]
    occurred_at: datetime.datetime
    created_at: datetime.datetime
    device_id: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        object_ = self.object_

        serial_pool_id = self.serial_pool_id

        gtin = self.gtin

        batch = self.batch

        expiry = self.expiry.isoformat()

        operation_id = self.operation_id

        requested = self.requested

        commissioned = self.commissioned

        rejected = []
        for rejected_item_data in self.rejected:
            rejected_item = rejected_item_data.to_dict()
            rejected.append(rejected_item)

        occurred_at = self.occurred_at.isoformat()

        created_at = self.created_at.isoformat()

        device_id: None | str | Unset
        if isinstance(self.device_id, Unset):
            device_id = UNSET
        else:
            device_id = self.device_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "object": object_,
                "serial_pool_id": serial_pool_id,
                "gtin": gtin,
                "batch": batch,
                "expiry": expiry,
                "operation_id": operation_id,
                "requested": requested,
                "commissioned": commissioned,
                "rejected": rejected,
                "occurred_at": occurred_at,
                "created_at": created_at,
            }
        )
        if device_id is not UNSET:
            field_dict["device_id"] = device_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.rejection import Rejection

        d = dict(src_dict)
        id = d.pop("id")

        object_ = cast(Literal["commissioning"], d.pop("object"))
        if object_ != "commissioning":
            raise ValueError(
                f"object must match const 'commissioning', got '{object_}'"
            )

        serial_pool_id = d.pop("serial_pool_id")

        gtin = d.pop("gtin")

        batch = d.pop("batch")

        expiry = datetime.date.fromisoformat(d.pop("expiry"))

        operation_id = d.pop("operation_id")

        requested = d.pop("requested")

        commissioned = d.pop("commissioned")

        rejected = []
        _rejected = d.pop("rejected")
        for rejected_item_data in _rejected:
            rejected_item = Rejection.from_dict(rejected_item_data)

            rejected.append(rejected_item)

        occurred_at = datetime.datetime.fromisoformat(d.pop("occurred_at"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        def _parse_device_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        device_id = _parse_device_id(d.pop("device_id", UNSET))

        commissioning = cls(
            id=id,
            object_=object_,
            serial_pool_id=serial_pool_id,
            gtin=gtin,
            batch=batch,
            expiry=expiry,
            operation_id=operation_id,
            requested=requested,
            commissioned=commissioned,
            rejected=rejected,
            occurred_at=occurred_at,
            created_at=created_at,
            device_id=device_id,
        )

        commissioning.additional_properties = d
        return commissioning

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
