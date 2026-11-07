# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from typing_extensions import Self

T = TypeVar("T", bound="TradeSharingDataItemAccessLogItem")


@_attrs_define
class TradeSharingDataItemAccessLogItem:
    at: datetime.datetime
    operation: str
    actor_roles: list[str]

    def to_dict(self) -> dict[str, Any]:
        at = self.at.isoformat()

        operation = self.operation

        actor_roles = self.actor_roles

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "at": at,
                "operation": operation,
                "actor_roles": actor_roles,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        at = datetime.datetime.fromisoformat(d.pop("at"))

        operation = d.pop("operation")

        actor_roles = cast(list[str], d.pop("actor_roles"))

        trade_sharing_data_item_access_log_item = cls(
            at=at,
            operation=operation,
            actor_roles=actor_roles,
        )

        return trade_sharing_data_item_access_log_item
