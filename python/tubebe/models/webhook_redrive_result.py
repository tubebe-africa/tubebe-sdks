# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import (
    Any,
    Literal,
    TypeVar,
    cast,
)

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

T = TypeVar("T", bound="WebhookRedriveResult")


@_attrs_define
class WebhookRedriveResult:
    object_: Literal["webhook_redrive"]
    endpoint_id: str
    redriven: int
    """ Failed deliveries queued again by this call (at most 1,000). """
    has_more: bool
    """ More failed deliveries match: call again (with a new Idempotency-Key). """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_

        endpoint_id = self.endpoint_id

        redriven = self.redriven

        has_more = self.has_more

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "endpoint_id": endpoint_id,
                "redriven": redriven,
                "has_more": has_more,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        object_ = cast(Literal["webhook_redrive"], d.pop("object"))
        if object_ != "webhook_redrive":
            raise ValueError(
                f"object must match const 'webhook_redrive', got '{object_}'"
            )

        endpoint_id = d.pop("endpoint_id")

        redriven = d.pop("redriven")

        has_more = d.pop("has_more")

        webhook_redrive_result = cls(
            object_=object_,
            endpoint_id=endpoint_id,
            redriven=redriven,
            has_more=has_more,
        )

        webhook_redrive_result.additional_properties = d
        return webhook_redrive_result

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
