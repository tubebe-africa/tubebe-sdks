# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.custodian_role import CustodianRole, check_custodian_role
from ..types import UNSET, Unset

T = TypeVar("T", bound="CustodianInput")


@_attrs_define
class CustodianInput:
    organization_id: str | Unset = UNSET
    name: str | Unset = UNSET
    role: CustodianRole | Unset = UNSET
    """ Who holds the goods. importer, distributor and retailer (ADR-EXP-02) are accepted only on a consignment's
    onward events, while trace_onward_legs_enabled is on; device assignments and handover readings do not take them
    yet. """

    def to_dict(self) -> dict[str, Any]:
        organization_id = self.organization_id

        name = self.name

        role: str | Unset = UNSET
        if not isinstance(self.role, Unset):
            role = self.role

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if organization_id is not UNSET:
            field_dict["organization_id"] = organization_id
        if name is not UNSET:
            field_dict["name"] = name
        if role is not UNSET:
            field_dict["role"] = role

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        organization_id = d.pop("organization_id", UNSET)

        name = d.pop("name", UNSET)

        _role = d.pop("role", UNSET)
        role: CustodianRole | Unset
        if isinstance(_role, Unset):
            role = UNSET
        else:
            role = check_custodian_role(_role)

        custodian_input = cls(
            organization_id=organization_id,
            name=name,
            role=role,
        )

        return custodian_input
