# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.channel_link_code_create_provider import (
    ChannelLinkCodeCreateProvider,
    check_channel_link_code_create_provider,
)

T = TypeVar("T", bound="ChannelLinkCodeCreate")


@_attrs_define
class ChannelLinkCodeCreate:
    provider: ChannelLinkCodeCreateProvider

    def to_dict(self) -> dict[str, Any]:
        provider: str = self.provider

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "provider": provider,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        provider = check_channel_link_code_create_provider(d.pop("provider"))

        channel_link_code_create = cls(
            provider=provider,
        )

        return channel_link_code_create
