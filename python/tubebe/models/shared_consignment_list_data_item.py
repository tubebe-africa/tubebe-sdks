# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.shared_under_2 import SharedUnder2


T = TypeVar("T", bound="SharedConsignmentListDataItem")


@_attrs_define
class SharedConsignmentListDataItem:
    consignment_id: str | Unset = UNSET
    number: str | Unset = UNSET
    status: str | Unset = UNSET
    destination_country: str | Unset = UNSET
    port_of_loading: str | Unset = UNSET
    port_of_discharge: str | Unset = UNSET
    shared_under: SharedUnder2 | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        consignment_id = self.consignment_id

        number = self.number

        status = self.status

        destination_country = self.destination_country

        port_of_loading = self.port_of_loading

        port_of_discharge = self.port_of_discharge

        shared_under: dict[str, Any] | Unset = UNSET
        if not isinstance(self.shared_under, Unset):
            shared_under = self.shared_under.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if consignment_id is not UNSET:
            field_dict["consignment_id"] = consignment_id
        if number is not UNSET:
            field_dict["number"] = number
        if status is not UNSET:
            field_dict["status"] = status
        if destination_country is not UNSET:
            field_dict["destination_country"] = destination_country
        if port_of_loading is not UNSET:
            field_dict["port_of_loading"] = port_of_loading
        if port_of_discharge is not UNSET:
            field_dict["port_of_discharge"] = port_of_discharge
        if shared_under is not UNSET:
            field_dict["shared_under"] = shared_under

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.shared_under_2 import SharedUnder2

        d = dict(src_dict)
        consignment_id = d.pop("consignment_id", UNSET)

        number = d.pop("number", UNSET)

        status = d.pop("status", UNSET)

        destination_country = d.pop("destination_country", UNSET)

        port_of_loading = d.pop("port_of_loading", UNSET)

        port_of_discharge = d.pop("port_of_discharge", UNSET)

        _shared_under = d.pop("shared_under", UNSET)
        shared_under: SharedUnder2 | Unset
        if isinstance(_shared_under, Unset):
            shared_under = UNSET
        else:
            shared_under = SharedUnder2.from_dict(_shared_under)

        shared_consignment_list_data_item = cls(
            consignment_id=consignment_id,
            number=number,
            status=status,
            destination_country=destination_country,
            port_of_loading=port_of_loading,
            port_of_discharge=port_of_discharge,
            shared_under=shared_under,
        )

        return shared_consignment_list_data_item
