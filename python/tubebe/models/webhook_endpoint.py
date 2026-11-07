# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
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

from ..models.webhook_endpoint_status import (
    WebhookEndpointStatus,
    check_webhook_endpoint_status,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="WebhookEndpoint")


@_attrs_define
class WebhookEndpoint:
    id: str
    object_: Literal["webhook_endpoint"]
    url: str
    """ HTTPS only. """
    event_types: list[str]
    """ Event types to deliver; ["*"] for all. """
    status: WebhookEndpointStatus
    created_at: datetime.datetime
    description: str | Unset = UNSET
    secret: str | Unset = UNSET
    """ Signing secret (whsec_…). Returned once: only in the first answer when the endpoint is created and when the
    secret is rotated. An idempotent replay of that request (same Idempotency-Key, Idempotent-Replayed: true) does
    not repeat it and carries secret_withheld instead; Tubebe stores the secret sealed and never shows it again. If
    it was lost, rotate the secret (POST /webhook-endpoints/{endpoint_id}/rotate-secret, with a new key). """
    secret_withheld: bool | Unset = UNSET
    """ Present (true) only on an idempotent replay of a create or a rotation: the secret was shown in the first
    answer and is not repeated. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        object_ = self.object_

        url = self.url

        event_types = self.event_types

        status: str = self.status

        created_at = self.created_at.isoformat()

        description = self.description

        secret = self.secret

        secret_withheld = self.secret_withheld

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "object": object_,
                "url": url,
                "event_types": event_types,
                "status": status,
                "created_at": created_at,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if secret is not UNSET:
            field_dict["secret"] = secret
        if secret_withheld is not UNSET:
            field_dict["secret_withheld"] = secret_withheld

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        object_ = cast(Literal["webhook_endpoint"], d.pop("object"))
        if object_ != "webhook_endpoint":
            raise ValueError(
                f"object must match const 'webhook_endpoint', got '{object_}'"
            )

        url = d.pop("url")

        event_types = cast(list[str], d.pop("event_types"))

        status = check_webhook_endpoint_status(d.pop("status"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        description = d.pop("description", UNSET)

        secret = d.pop("secret", UNSET)

        secret_withheld = d.pop("secret_withheld", UNSET)

        webhook_endpoint = cls(
            id=id,
            object_=object_,
            url=url,
            event_types=event_types,
            status=status,
            created_at=created_at,
            description=description,
            secret=secret,
            secret_withheld=secret_withheld,
        )

        webhook_endpoint.additional_properties = d
        return webhook_endpoint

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
