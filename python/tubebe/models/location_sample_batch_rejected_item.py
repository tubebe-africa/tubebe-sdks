# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.location_sample_batch_rejected_item_reason import (
    LocationSampleBatchRejectedItemReason,
    check_location_sample_batch_rejected_item_reason,
)

T = TypeVar("T", bound="LocationSampleBatchRejectedItem")


@_attrs_define
class LocationSampleBatchRejectedItem:
    index: int
    """ The sample's position in samples. """
    reason: LocationSampleBatchRejectedItemReason
    """ before_session: before the session started; in_the_future: more than 2 minutes ahead of Tubebe's clock;
    accuracy_too_low: worse than 1,000 m; too_frequent: less than 10 seconds after the previous accepted sample. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        index = self.index

        reason: str = self.reason

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "index": index,
                "reason": reason,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        index = d.pop("index")

        reason = check_location_sample_batch_rejected_item_reason(d.pop("reason"))

        location_sample_batch_rejected_item = cls(
            index=index,
            reason=reason,
        )

        location_sample_batch_rejected_item.additional_properties = d
        return location_sample_batch_rejected_item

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
