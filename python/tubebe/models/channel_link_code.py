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

from ..models.channel_link_code_provider import (
    ChannelLinkCodeProvider,
    check_channel_link_code_provider,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="ChannelLinkCode")


@_attrs_define
class ChannelLinkCode:
    object_: Literal["channel_link_code"]
    id: str
    provider: ChannelLinkCodeProvider
    code: str
    """ Shown once; send it as a message from the account to link. """
    expires_at: datetime.datetime
    valid_for_minutes: int
    send_to: str | Unset = UNSET
    """ Where to send the code: the WhatsApp number (E.164), or the Telegram bot's t.me link. """
    deep_link: str | Unset = UNSET
    """ A link that opens the chat with the code already in it: wa.me with the code as the message (WhatsApp), or
    the bot's t.me link with the code as its start parameter (Telegram). Show it as a QR code to scan with the
    phone, or as a button on the phone itself. It carries the code, so treat it like the code: shown once, never
    stored. Absent when send_to is. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_

        id = self.id

        provider: str = self.provider

        code = self.code

        expires_at = self.expires_at.isoformat()

        valid_for_minutes = self.valid_for_minutes

        send_to = self.send_to

        deep_link = self.deep_link

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "id": id,
                "provider": provider,
                "code": code,
                "expires_at": expires_at,
                "valid_for_minutes": valid_for_minutes,
            }
        )
        if send_to is not UNSET:
            field_dict["send_to"] = send_to
        if deep_link is not UNSET:
            field_dict["deep_link"] = deep_link

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        object_ = cast(Literal["channel_link_code"], d.pop("object"))
        if object_ != "channel_link_code":
            raise ValueError(
                f"object must match const 'channel_link_code', got '{object_}'"
            )

        id = d.pop("id")

        provider = check_channel_link_code_provider(d.pop("provider"))

        code = d.pop("code")

        expires_at = datetime.datetime.fromisoformat(d.pop("expires_at"))

        valid_for_minutes = d.pop("valid_for_minutes")

        send_to = d.pop("send_to", UNSET)

        deep_link = d.pop("deep_link", UNSET)

        channel_link_code = cls(
            object_=object_,
            id=id,
            provider=provider,
            code=code,
            expires_at=expires_at,
            valid_for_minutes=valid_for_minutes,
            send_to=send_to,
            deep_link=deep_link,
        )

        channel_link_code.additional_properties = d
        return channel_link_code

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
