# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

T = TypeVar("T", bound="ConsumerCheckSettingsUpdate")


@_attrs_define
class ConsumerCheckSettingsUpdate:
    name_on_consumer_checks: bool

    def to_dict(self) -> dict[str, Any]:
        name_on_consumer_checks = self.name_on_consumer_checks

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name_on_consumer_checks": name_on_consumer_checks,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        name_on_consumer_checks = d.pop("name_on_consumer_checks")

        consumer_check_settings_update = cls(
            name_on_consumer_checks=name_on_consumer_checks,
        )

        return consumer_check_settings_update
