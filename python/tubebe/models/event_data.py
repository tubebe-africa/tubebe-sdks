# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.event_data_epcis import EventDataEpcis
    from ..models.event_data_object import EventDataObject
    from ..models.event_data_previous_attributes import EventDataPreviousAttributes


T = TypeVar("T", bound="EventData")


@_attrs_define
class EventData:
    """Snapshot of the object after the change (`data.object`), plus `data.epcis` (an EPCIS 2.0 event) for physical
    movements.

    """

    object_: EventDataObject
    previous_attributes: EventDataPreviousAttributes | Unset = UNSET
    """ Changed fields and their prior values. """
    epcis: EventDataEpcis | Unset = UNSET
    """ EPCIS 2.0 ObjectEvent / AggregationEvent / TransactionEvent (JSON-LD), or an EPCISDocument when one event
    needs two (received units split into good and damaged). Sent with shipment.dispatched and delivery.completed
    (2026-10-25), as api/mappings/epcis.md fills it; never personal data. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.to_dict()

        previous_attributes: dict[str, Any] | Unset = UNSET
        if not isinstance(self.previous_attributes, Unset):
            previous_attributes = self.previous_attributes.to_dict()

        epcis: dict[str, Any] | Unset = UNSET
        if not isinstance(self.epcis, Unset):
            epcis = self.epcis.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
            }
        )
        if previous_attributes is not UNSET:
            field_dict["previous_attributes"] = previous_attributes
        if epcis is not UNSET:
            field_dict["epcis"] = epcis

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.event_data_epcis import EventDataEpcis
        from ..models.event_data_object import EventDataObject
        from ..models.event_data_previous_attributes import (
            EventDataPreviousAttributes,
        )

        d = dict(src_dict)
        object_ = EventDataObject.from_dict(d.pop("object"))

        _previous_attributes = d.pop("previous_attributes", UNSET)
        previous_attributes: EventDataPreviousAttributes | Unset
        if isinstance(_previous_attributes, Unset):
            previous_attributes = UNSET
        else:
            previous_attributes = EventDataPreviousAttributes.from_dict(
                _previous_attributes
            )

        _epcis = d.pop("epcis", UNSET)
        epcis: EventDataEpcis | Unset
        if isinstance(_epcis, Unset):
            epcis = UNSET
        else:
            epcis = EventDataEpcis.from_dict(_epcis)

        event_data = cls(
            object_=object_,
            previous_attributes=previous_attributes,
            epcis=epcis,
        )

        event_data.additional_properties = d
        return event_data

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
