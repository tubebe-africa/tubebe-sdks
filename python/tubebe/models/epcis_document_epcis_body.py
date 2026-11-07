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
    from ..models.epcis_document_epcis_body_event_list_item import (
        EPCISDocumentEpcisBodyEventListItem,
    )


T = TypeVar("T", bound="EPCISDocumentEpcisBody")


@_attrs_define
class EPCISDocumentEpcisBody:
    event_list: list[EPCISDocumentEpcisBodyEventListItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        event_list: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.event_list, Unset):
            event_list = []
            for event_list_item_data in self.event_list:
                event_list_item = event_list_item_data.to_dict()
                event_list.append(event_list_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if event_list is not UNSET:
            field_dict["eventList"] = event_list

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.epcis_document_epcis_body_event_list_item import (
            EPCISDocumentEpcisBodyEventListItem,
        )

        d = dict(src_dict)
        _event_list = d.pop("eventList", UNSET)
        event_list: list[EPCISDocumentEpcisBodyEventListItem] | Unset = UNSET
        if _event_list is not UNSET:
            event_list = []
            for event_list_item_data in _event_list:
                event_list_item = EPCISDocumentEpcisBodyEventListItem.from_dict(
                    event_list_item_data
                )

                event_list.append(event_list_item)

        epcis_document_epcis_body = cls(
            event_list=event_list,
        )

        epcis_document_epcis_body.additional_properties = d
        return epcis_document_epcis_body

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
