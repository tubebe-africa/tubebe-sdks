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

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.control_number_sequences_data_item import (
        ControlNumberSequencesDataItem,
    )


T = TypeVar("T", bound="ControlNumberSequences")


@_attrs_define
class ControlNumberSequences:
    """Every control-number sequence of a connection's current partner profile and where it stands."""

    object_: Literal["control_number_sequences"]
    has_more: bool
    """ Always false: a profile has at most 20 sequences, all on one page. """
    connection_id: str
    profile_version: int
    """ The profile version whose sequence settings are shown. """
    data: list[ControlNumberSequencesDataItem]
    next_cursor: None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_

        has_more = self.has_more

        connection_id = self.connection_id

        profile_version = self.profile_version

        data = []
        for data_item_data in self.data:
            data_item = data_item_data.to_dict()
            data.append(data_item)

        next_cursor = self.next_cursor

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "has_more": has_more,
                "connection_id": connection_id,
                "profile_version": profile_version,
                "data": data,
            }
        )
        if next_cursor is not UNSET:
            field_dict["next_cursor"] = next_cursor

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.control_number_sequences_data_item import (
            ControlNumberSequencesDataItem,
        )

        d = dict(src_dict)
        object_ = cast(Literal["control_number_sequences"], d.pop("object"))
        if object_ != "control_number_sequences":
            raise ValueError(
                f"object must match const 'control_number_sequences', got '{object_}'"
            )

        has_more = d.pop("has_more")

        connection_id = d.pop("connection_id")

        profile_version = d.pop("profile_version")

        data = []
        _data = d.pop("data")
        for data_item_data in _data:
            data_item = ControlNumberSequencesDataItem.from_dict(data_item_data)

            data.append(data_item)

        next_cursor = d.pop("next_cursor", UNSET)

        control_number_sequences = cls(
            object_=object_,
            has_more=has_more,
            connection_id=connection_id,
            profile_version=profile_version,
            data=data,
            next_cursor=next_cursor,
        )

        control_number_sequences.additional_properties = d
        return control_number_sequences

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
