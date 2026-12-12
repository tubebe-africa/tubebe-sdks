# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.etims_item_registration_result_answered_by import (
    EtimsItemRegistrationResultAnsweredBy,
    check_etims_item_registration_result_answered_by,
)
from ..models.etims_item_registration_result_object import (
    EtimsItemRegistrationResultObject,
    check_etims_item_registration_result_object,
)

if TYPE_CHECKING:
    from ..models.etims_item_registration_item import EtimsItemRegistrationItem


T = TypeVar("T", bound="EtimsItemRegistrationResult")


@_attrs_define
class EtimsItemRegistrationResult:
    object_: EtimsItemRegistrationResultObject
    solution_id: str
    """ The issuing OSCU solution the items are registered for. """
    answered_by: EtimsItemRegistrationResultAnsweredBy
    """ KRA's sandbox, or Tubebe's simulated KRA. """
    registered: int
    existing: int
    refused: int
    stopped: bool
    """ True when an unknown outcome or the time limit stopped the run (the rest is not_sent). """
    items: list[EtimsItemRegistrationItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_: str = self.object_

        solution_id = self.solution_id

        answered_by: str = self.answered_by

        registered = self.registered

        existing = self.existing

        refused = self.refused

        stopped = self.stopped

        items = []
        for items_item_data in self.items:
            items_item = items_item_data.to_dict()
            items.append(items_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "solution_id": solution_id,
                "answered_by": answered_by,
                "registered": registered,
                "existing": existing,
                "refused": refused,
                "stopped": stopped,
                "items": items,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.etims_item_registration_item import (
            EtimsItemRegistrationItem,
        )

        d = dict(src_dict)
        object_ = check_etims_item_registration_result_object(d.pop("object"))

        solution_id = d.pop("solution_id")

        answered_by = check_etims_item_registration_result_answered_by(
            d.pop("answered_by")
        )

        registered = d.pop("registered")

        existing = d.pop("existing")

        refused = d.pop("refused")

        stopped = d.pop("stopped")

        items = []
        _items = d.pop("items")
        for items_item_data in _items:
            items_item = EtimsItemRegistrationItem.from_dict(items_item_data)

            items.append(items_item)

        etims_item_registration_result = cls(
            object_=object_,
            solution_id=solution_id,
            answered_by=answered_by,
            registered=registered,
            existing=existing,
            refused=refused,
            stopped=stopped,
            items=items,
        )

        etims_item_registration_result.additional_properties = d
        return etims_item_registration_result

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
