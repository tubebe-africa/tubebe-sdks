# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.approval_operation_method import (
    ApprovalOperationMethod,
    check_approval_operation_method,
)

T = TypeVar("T", bound="ApprovalOperation")


@_attrs_define
class ApprovalOperation:
    """The call to make once approved, with the header Tubebe-Approval set to the approval's ID."""

    method: ApprovalOperationMethod
    path: str
    scope: str
    """ The scope the operation needs (the requester and the approver hold it too). """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        method: str = self.method

        path = self.path

        scope = self.scope

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "method": method,
                "path": path,
                "scope": scope,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        method = check_approval_operation_method(d.pop("method"))

        path = d.pop("path")

        scope = d.pop("scope")

        approval_operation = cls(
            method=method,
            path=path,
            scope=scope,
        )

        approval_operation.additional_properties = d
        return approval_operation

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
