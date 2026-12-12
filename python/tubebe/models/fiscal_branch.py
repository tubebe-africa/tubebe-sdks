# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.fiscal_branch_object import FiscalBranchObject, check_fiscal_branch_object
from ..models.fiscal_branch_solution_mode_type_1 import (
    FiscalBranchSolutionModeType1,
    check_fiscal_branch_solution_mode_type_1,
)
from ..models.fiscal_branch_solution_mode_type_2_type_1 import (
    FiscalBranchSolutionModeType2Type1,
    check_fiscal_branch_solution_mode_type_2_type_1,
)
from ..models.fiscal_branch_solution_mode_type_3_type_1 import (
    FiscalBranchSolutionModeType3Type1,
    check_fiscal_branch_solution_mode_type_3_type_1,
)

T = TypeVar("T", bound="FiscalBranch")


@_attrs_define
class FiscalBranch:
    """One of your KRA branches (bhfId) and the location (outlet) mapped to it. The outlet's inventory movements are
    reported to KRA under this branch, and accepted imports and purchases of its solution are received there.

    """

    id: str
    object_: FiscalBranchObject
    kra_branch_id: str
    """ KRA's bhfId; 00 is the head office. """
    name: None | str
    """ The branch name KRA holds. """
    is_head_office: bool
    location_id: None | str
    """ Your location mapped to this branch; null when none (its stock is not reported). """
    solution_id: None | str
    """ The branch's issuing OSCU solution; null when it has none. """
    solution_mode: (
        FiscalBranchSolutionModeType1
        | FiscalBranchSolutionModeType2Type1
        | FiscalBranchSolutionModeType3Type1
        | None
    )
    """ simulated: Tubebe's simulated KRA; sandbox: KRA's sandbox; live: KRA. """
    reporting: bool
    """ Whether the branch's solution reports to KRA (mode simulated, sandbox or live). """
    waiting_receipts: int
    """ Accepted imports and purchases of this branch whose stock waits for a mapped outlet (stock_receipt
    no_location). """
    created_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        object_: str = self.object_

        kra_branch_id = self.kra_branch_id

        name: None | str
        name = self.name

        is_head_office = self.is_head_office

        location_id: None | str
        location_id = self.location_id

        solution_id: None | str
        solution_id = self.solution_id

        solution_mode: None | str
        if (
            isinstance(self.solution_mode, str)
            or isinstance(self.solution_mode, str)
            or isinstance(self.solution_mode, str)
        ):
            solution_mode = self.solution_mode
        else:
            solution_mode = self.solution_mode

        reporting = self.reporting

        waiting_receipts = self.waiting_receipts

        created_at = self.created_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "object": object_,
                "kra_branch_id": kra_branch_id,
                "name": name,
                "is_head_office": is_head_office,
                "location_id": location_id,
                "solution_id": solution_id,
                "solution_mode": solution_mode,
                "reporting": reporting,
                "waiting_receipts": waiting_receipts,
                "created_at": created_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        object_ = check_fiscal_branch_object(d.pop("object"))

        kra_branch_id = d.pop("kra_branch_id")

        def _parse_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        name = _parse_name(d.pop("name"))

        is_head_office = d.pop("is_head_office")

        def _parse_location_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        location_id = _parse_location_id(d.pop("location_id"))

        def _parse_solution_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        solution_id = _parse_solution_id(d.pop("solution_id"))

        def _parse_solution_mode(
            data: object,
        ) -> (
            FiscalBranchSolutionModeType1
            | FiscalBranchSolutionModeType2Type1
            | FiscalBranchSolutionModeType3Type1
            | None
        ):
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                solution_mode_type_1 = check_fiscal_branch_solution_mode_type_1(data)

                return solution_mode_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                solution_mode_type_2_type_1 = (
                    check_fiscal_branch_solution_mode_type_2_type_1(data)
                )

                return solution_mode_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                solution_mode_type_3_type_1 = (
                    check_fiscal_branch_solution_mode_type_3_type_1(data)
                )

                return solution_mode_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                FiscalBranchSolutionModeType1
                | FiscalBranchSolutionModeType2Type1
                | FiscalBranchSolutionModeType3Type1
                | None,
                data,
            )

        solution_mode = _parse_solution_mode(d.pop("solution_mode"))

        reporting = d.pop("reporting")

        waiting_receipts = d.pop("waiting_receipts")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        fiscal_branch = cls(
            id=id,
            object_=object_,
            kra_branch_id=kra_branch_id,
            name=name,
            is_head_office=is_head_office,
            location_id=location_id,
            solution_id=solution_id,
            solution_mode=solution_mode,
            reporting=reporting,
            waiting_receipts=waiting_receipts,
            created_at=created_at,
        )

        fiscal_branch.additional_properties = d
        return fiscal_branch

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
