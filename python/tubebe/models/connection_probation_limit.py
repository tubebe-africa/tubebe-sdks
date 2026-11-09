# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.connection_probation_limit_source import (
    ConnectionProbationLimitSource,
    check_connection_probation_limit_source,
)

T = TypeVar("T", bound="ConnectionProbationLimit")


@_attrs_define
class ConnectionProbationLimit:
    """The limit writes through the connection run at while it is on probation: the default (2 per second with a burst of
    30), or one Tubebe staff set for this connection (an agreed first import, or a connection under watch). It never
    raises your organisation's ordinary rate limit.

    """

    rate_per_second: int
    burst: int
    source: ConnectionProbationLimitSource
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        rate_per_second = self.rate_per_second

        burst = self.burst

        source: str = self.source

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "rate_per_second": rate_per_second,
                "burst": burst,
                "source": source,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        rate_per_second = d.pop("rate_per_second")

        burst = d.pop("burst")

        source = check_connection_probation_limit_source(d.pop("source"))

        connection_probation_limit = cls(
            rate_per_second=rate_per_second,
            burst=burst,
            source=source,
        )

        connection_probation_limit.additional_properties = d
        return connection_probation_limit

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
