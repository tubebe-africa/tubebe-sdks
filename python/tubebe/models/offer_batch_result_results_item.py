# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.offer_batch_result_results_item_status import (
    OfferBatchResultResultsItemStatus,
    check_offer_batch_result_results_item_status,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.problem import Problem


T = TypeVar("T", bound="OfferBatchResultResultsItem")


@_attrs_define
class OfferBatchResultResultsItem:
    index: int
    """ The item's position in items, from 0. """
    status: OfferBatchResultResultsItemStatus
    offer_id: str | Unset = UNSET
    """ The offer published; absent when rejected. """
    problem: Problem | Unset = UNSET
    """ RFC 9457 problem details. Branch on `code`, never on `title` or `detail`. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        index = self.index

        status: str = self.status

        offer_id = self.offer_id

        problem: dict[str, Any] | Unset = UNSET
        if not isinstance(self.problem, Unset):
            problem = self.problem.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "index": index,
                "status": status,
            }
        )
        if offer_id is not UNSET:
            field_dict["offer_id"] = offer_id
        if problem is not UNSET:
            field_dict["problem"] = problem

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.problem import Problem

        d = dict(src_dict)
        index = d.pop("index")

        status = check_offer_batch_result_results_item_status(d.pop("status"))

        offer_id = d.pop("offer_id", UNSET)

        _problem = d.pop("problem", UNSET)
        problem: Problem | Unset
        if isinstance(_problem, Unset):
            problem = UNSET
        else:
            problem = Problem.from_dict(_problem)

        offer_batch_result_results_item = cls(
            index=index,
            status=status,
            offer_id=offer_id,
            problem=problem,
        )

        offer_batch_result_results_item.additional_properties = d
        return offer_batch_result_results_item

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
