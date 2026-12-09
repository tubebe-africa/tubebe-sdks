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

from ..models.reading_batch_source import ReadingBatchSource, check_reading_batch_source
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.reading_batch_rejected_item import ReadingBatchRejectedItem


T = TypeVar("T", bound="ReadingBatch")


@_attrs_define
class ReadingBatch:
    id: str
    object_: Literal["reading_batch"]
    source: ReadingBatchSource
    device_id: str
    received: int
    accepted: int
    duplicates: int
    rejected: list[ReadingBatchRejectedItem]
    alerts_opened: list[str]
    alerts_closed: list[str]
    received_at: datetime.datetime
    signing_key_id: None | str | Unset = UNSET
    """ The device signing key that signed this batch (0310); its signature and the signed body are kept. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        object_ = self.object_

        source: str = self.source

        device_id = self.device_id

        received = self.received

        accepted = self.accepted

        duplicates = self.duplicates

        rejected = []
        for rejected_item_data in self.rejected:
            rejected_item = rejected_item_data.to_dict()
            rejected.append(rejected_item)

        alerts_opened = self.alerts_opened

        alerts_closed = self.alerts_closed

        received_at = self.received_at.isoformat()

        signing_key_id: None | str | Unset
        if isinstance(self.signing_key_id, Unset):
            signing_key_id = UNSET
        else:
            signing_key_id = self.signing_key_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "object": object_,
                "source": source,
                "device_id": device_id,
                "received": received,
                "accepted": accepted,
                "duplicates": duplicates,
                "rejected": rejected,
                "alerts_opened": alerts_opened,
                "alerts_closed": alerts_closed,
                "received_at": received_at,
            }
        )
        if signing_key_id is not UNSET:
            field_dict["signing_key_id"] = signing_key_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.reading_batch_rejected_item import (
            ReadingBatchRejectedItem,
        )

        d = dict(src_dict)
        id = d.pop("id")

        object_ = cast(Literal["reading_batch"], d.pop("object"))
        if object_ != "reading_batch":
            raise ValueError(
                f"object must match const 'reading_batch', got '{object_}'"
            )

        source = check_reading_batch_source(d.pop("source"))

        device_id = d.pop("device_id")

        received = d.pop("received")

        accepted = d.pop("accepted")

        duplicates = d.pop("duplicates")

        rejected = []
        _rejected = d.pop("rejected")
        for rejected_item_data in _rejected:
            rejected_item = ReadingBatchRejectedItem.from_dict(rejected_item_data)

            rejected.append(rejected_item)

        alerts_opened = cast(list[str], d.pop("alerts_opened"))

        alerts_closed = cast(list[str], d.pop("alerts_closed"))

        received_at = datetime.datetime.fromisoformat(d.pop("received_at"))

        def _parse_signing_key_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        signing_key_id = _parse_signing_key_id(d.pop("signing_key_id", UNSET))

        reading_batch = cls(
            id=id,
            object_=object_,
            source=source,
            device_id=device_id,
            received=received,
            accepted=accepted,
            duplicates=duplicates,
            rejected=rejected,
            alerts_opened=alerts_opened,
            alerts_closed=alerts_closed,
            received_at=received_at,
            signing_key_id=signing_key_id,
        )

        reading_batch.additional_properties = d
        return reading_batch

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
