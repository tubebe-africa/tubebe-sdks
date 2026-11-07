# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.reading_batch_create_source import (
    ReadingBatchCreateSource,
    check_reading_batch_create_source,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.reading import Reading
    from ..models.reading_link import ReadingLink


T = TypeVar("T", bound="ReadingBatchCreate")


@_attrs_define
class ReadingBatchCreate:
    readings: list[Reading]
    device_id: str | Unset = UNSET
    vendor: str | Unset = UNSET
    serial: str | Unset = UNSET
    source: ReadingBatchCreateSource | Unset = UNSET
    link: ReadingLink | Unset = UNSET
    """ Explicit links that win over the device's assignment. """

    def to_dict(self) -> dict[str, Any]:
        readings = []
        for readings_item_data in self.readings:
            readings_item = readings_item_data.to_dict()
            readings.append(readings_item)

        device_id = self.device_id

        vendor = self.vendor

        serial = self.serial

        source: str | Unset = UNSET
        if not isinstance(self.source, Unset):
            source = self.source

        link: dict[str, Any] | Unset = UNSET
        if not isinstance(self.link, Unset):
            link = self.link.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "readings": readings,
            }
        )
        if device_id is not UNSET:
            field_dict["device_id"] = device_id
        if vendor is not UNSET:
            field_dict["vendor"] = vendor
        if serial is not UNSET:
            field_dict["serial"] = serial
        if source is not UNSET:
            field_dict["source"] = source
        if link is not UNSET:
            field_dict["link"] = link

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.reading import Reading
        from ..models.reading_link import ReadingLink

        d = dict(src_dict)
        readings = []
        _readings = d.pop("readings")
        for readings_item_data in _readings:
            readings_item = Reading.from_dict(readings_item_data)

            readings.append(readings_item)

        device_id = d.pop("device_id", UNSET)

        vendor = d.pop("vendor", UNSET)

        serial = d.pop("serial", UNSET)

        _source = d.pop("source", UNSET)
        source: ReadingBatchCreateSource | Unset
        if isinstance(_source, Unset):
            source = UNSET
        else:
            source = check_reading_batch_create_source(_source)

        _link = d.pop("link", UNSET)
        link: ReadingLink | Unset
        if isinstance(_link, Unset):
            link = UNSET
        else:
            link = ReadingLink.from_dict(_link)

        reading_batch_create = cls(
            readings=readings,
            device_id=device_id,
            vendor=vendor,
            serial=serial,
            source=source,
            link=link,
        )

        return reading_batch_create
