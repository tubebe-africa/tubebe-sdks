# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.money import Money


T = TypeVar("T", bound="OrderDraftConfirm")


@_attrs_define
class OrderDraftConfirm:
    version: int
    """ The version you read. """
    expected_total: Money | Unset = UNSET
    """ A monetary amount. `amount` is a decimal string, never a float. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        version = self.version

        expected_total: dict[str, Any] | Unset = UNSET
        if not isinstance(self.expected_total, Unset):
            expected_total = self.expected_total.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "version": version,
            }
        )
        if expected_total is not UNSET:
            field_dict["expected_total"] = expected_total

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.money import Money

        d = dict(src_dict)
        version = d.pop("version")

        _expected_total = d.pop("expected_total", UNSET)
        expected_total: Money | Unset
        if isinstance(_expected_total, Unset):
            expected_total = UNSET
        else:
            expected_total = Money.from_dict(_expected_total)

        order_draft_confirm = cls(
            version=version,
            expected_total=expected_total,
        )

        order_draft_confirm.additional_properties = d
        return order_draft_confirm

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
