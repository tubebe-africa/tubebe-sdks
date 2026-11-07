# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import (
    Any,
    Literal,
    TypeVar,
    cast,
)

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.solution_status import SolutionStatus, check_solution_status
from ..types import UNSET, Unset

T = TypeVar("T", bound="Solution")


@_attrs_define
class Solution:
    id: str
    object_: Literal["partner_solution"]
    name: str
    status: SolutionStatus
    version: int
    created_at: datetime.datetime
    description: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        object_ = self.object_

        name = self.name

        status: str = self.status

        version = self.version

        created_at = self.created_at.isoformat()

        description = self.description

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "object": object_,
                "name": name,
                "status": status,
                "version": version,
                "created_at": created_at,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        object_ = cast(Literal["partner_solution"], d.pop("object"))
        if object_ != "partner_solution":
            raise ValueError(
                f"object must match const 'partner_solution', got '{object_}'"
            )

        name = d.pop("name")

        status = check_solution_status(d.pop("status"))

        version = d.pop("version")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        description = d.pop("description", UNSET)

        solution = cls(
            id=id,
            object_=object_,
            name=name,
            status=status,
            version=version,
            created_at=created_at,
            description=description,
        )

        return solution
