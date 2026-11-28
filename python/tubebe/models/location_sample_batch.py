# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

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

if TYPE_CHECKING:
    from ..models.location_sample_batch_rejected_item import (
        LocationSampleBatchRejectedItem,
    )


T = TypeVar("T", bound="LocationSampleBatch")


@_attrs_define
class LocationSampleBatch:
    """What happened to each sample of the batch. No position is returned."""

    object_: Literal["location_sample_batch"]
    session_id: str
    accepted: int
    """ Stored, suspect ones included. """
    suspect: int
    """ Stored but marked suspect (an implied speed above 200 km/h): never shown in a view. """
    rejected: list[LocationSampleBatchRejectedItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_

        session_id = self.session_id

        accepted = self.accepted

        suspect = self.suspect

        rejected = []
        for rejected_item_data in self.rejected:
            rejected_item = rejected_item_data.to_dict()
            rejected.append(rejected_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "session_id": session_id,
                "accepted": accepted,
                "suspect": suspect,
                "rejected": rejected,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.location_sample_batch_rejected_item import (
            LocationSampleBatchRejectedItem,
        )

        d = dict(src_dict)
        object_ = cast(Literal["location_sample_batch"], d.pop("object"))
        if object_ != "location_sample_batch":
            raise ValueError(
                f"object must match const 'location_sample_batch', got '{object_}'"
            )

        session_id = d.pop("session_id")

        accepted = d.pop("accepted")

        suspect = d.pop("suspect")

        rejected = []
        _rejected = d.pop("rejected")
        for rejected_item_data in _rejected:
            rejected_item = LocationSampleBatchRejectedItem.from_dict(
                rejected_item_data
            )

            rejected.append(rejected_item)

        location_sample_batch = cls(
            object_=object_,
            session_id=session_id,
            accepted=accepted,
            suspect=suspect,
            rejected=rejected,
        )

        location_sample_batch.additional_properties = d
        return location_sample_batch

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
