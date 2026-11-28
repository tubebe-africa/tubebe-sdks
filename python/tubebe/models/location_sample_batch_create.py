# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

if TYPE_CHECKING:
    from ..models.location_sample_input import LocationSampleInput


T = TypeVar("T", bound="LocationSampleBatchCreate")


@_attrs_define
class LocationSampleBatchCreate:
    samples: list[LocationSampleInput]
    """ Up to 50 fixes, in any order (taken in time order). """

    def to_dict(self) -> dict[str, Any]:
        samples = []
        for samples_item_data in self.samples:
            samples_item = samples_item_data.to_dict()
            samples.append(samples_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "samples": samples,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.location_sample_input import LocationSampleInput

        d = dict(src_dict)
        samples = []
        _samples = d.pop("samples")
        for samples_item_data in _samples:
            samples_item = LocationSampleInput.from_dict(samples_item_data)

            samples.append(samples_item)

        location_sample_batch_create = cls(
            samples=samples,
        )

        return location_sample_batch_create
