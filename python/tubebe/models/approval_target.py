# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.approval_target_object import (
    ApprovalTargetObject,
    check_approval_target_object,
)

T = TypeVar("T", bound="ApprovalTarget")


@_attrs_define
class ApprovalTarget:
    """The object the action applies to, pinned at its version when the approval was requested."""

    object_: ApprovalTargetObject
    id: str
    """ The object's ID (the organisation's ID for approval_policy). """
    etag: str
    """ The version approved; if the object changes, the approval is void. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_: str = self.object_

        id = self.id

        etag = self.etag

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "id": id,
                "etag": etag,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        object_ = check_approval_target_object(d.pop("object"))

        id = d.pop("id")

        etag = d.pop("etag")

        approval_target = cls(
            object_=object_,
            id=id,
            etag=etag,
        )

        approval_target.additional_properties = d
        return approval_target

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
