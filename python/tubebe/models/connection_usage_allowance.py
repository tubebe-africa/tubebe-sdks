# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

T = TypeVar("T", bound="ConnectionUsageAllowance")


@_attrs_define
class ConnectionUsageAllowance:
    included: int | None
    """ The connections your plan or order form includes; null when you have no limit. """
    in_use: int
    """ Your connections that are not disabled. A paused connection keeps its place. """
    enforced: bool
    """ Whether a connection above the allowance is refused today (409 connection_allowance_reached). """
    reached: bool
    """ Every included connection is in use. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        included: int | None
        included = self.included

        in_use = self.in_use

        enforced = self.enforced

        reached = self.reached

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "included": included,
                "in_use": in_use,
                "enforced": enforced,
                "reached": reached,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)

        def _parse_included(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        included = _parse_included(d.pop("included"))

        in_use = d.pop("in_use")

        enforced = d.pop("enforced")

        reached = d.pop("reached")

        connection_usage_allowance = cls(
            included=included,
            in_use=in_use,
            enforced=enforced,
            reached=reached,
        )

        connection_usage_allowance.additional_properties = d
        return connection_usage_allowance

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
