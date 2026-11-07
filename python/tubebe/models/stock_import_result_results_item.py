# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.stock_import_result_results_item_status import (
    StockImportResultResultsItemStatus,
    check_stock_import_result_results_item_status,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.problem import Problem
    from ..models.stock_movement import StockMovement


T = TypeVar("T", bound="StockImportResultResultsItem")


@_attrs_define
class StockImportResultResultsItem:
    index: int
    """ From 0. """
    row: int
    """ The data row, from 1 (the header is not counted). """
    line: int
    """ The line of the file where the row starts (the header is line 1). """
    operation_id: str
    status: StockImportResultResultsItemStatus
    """ duplicate: already recorded with the same content (the original movement is returned). """
    movement: StockMovement | Unset = UNSET
    """ One committed stock operation (append-only). Effects on on_hand: receipt +, sale −, return +, adjustment ±
    (signed quantity via `direction`), count sets the balance as of `occurred_at`, quarantine and release move stock
    between available and quarantined (on_hand unchanged), disposal removes quarantined stock. """
    problem: Problem | Unset = UNSET
    """ RFC 9457 problem details. Branch on `code`, never on `title` or `detail`. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        index = self.index

        row = self.row

        line = self.line

        operation_id = self.operation_id

        status: str = self.status

        movement: dict[str, Any] | Unset = UNSET
        if not isinstance(self.movement, Unset):
            movement = self.movement.to_dict()

        problem: dict[str, Any] | Unset = UNSET
        if not isinstance(self.problem, Unset):
            problem = self.problem.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "index": index,
                "row": row,
                "line": line,
                "operation_id": operation_id,
                "status": status,
            }
        )
        if movement is not UNSET:
            field_dict["movement"] = movement
        if problem is not UNSET:
            field_dict["problem"] = problem

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.problem import Problem
        from ..models.stock_movement import StockMovement

        d = dict(src_dict)
        index = d.pop("index")

        row = d.pop("row")

        line = d.pop("line")

        operation_id = d.pop("operation_id")

        status = check_stock_import_result_results_item_status(d.pop("status"))

        _movement = d.pop("movement", UNSET)
        movement: StockMovement | Unset
        if isinstance(_movement, Unset):
            movement = UNSET
        else:
            movement = StockMovement.from_dict(_movement)

        _problem = d.pop("problem", UNSET)
        problem: Problem | Unset
        if isinstance(_problem, Unset):
            problem = UNSET
        else:
            problem = Problem.from_dict(_problem)

        stock_import_result_results_item = cls(
            index=index,
            row=row,
            line=line,
            operation_id=operation_id,
            status=status,
            movement=movement,
            problem=problem,
        )

        stock_import_result_results_item.additional_properties = d
        return stock_import_result_results_item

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
