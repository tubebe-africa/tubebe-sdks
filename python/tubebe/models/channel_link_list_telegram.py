# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="ChannelLinkListTelegram")


@_attrs_define
class ChannelLinkListTelegram:
    """Telegram: whether a code can be requested for this organisation now (linking enabled for the organisation and the
    bot configured), and the bot to send it to.

    """

    available: bool
    """ Whether a Telegram code can be requested for this organisation now. """
    bot_username: str | Unset = UNSET
    """ The bot's username, without the @. """
    send_to: str | Unset = UNSET
    """ The bot's t.me link: open it and send the code as a message. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        available = self.available

        bot_username = self.bot_username

        send_to = self.send_to

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "available": available,
            }
        )
        if bot_username is not UNSET:
            field_dict["bot_username"] = bot_username
        if send_to is not UNSET:
            field_dict["send_to"] = send_to

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        available = d.pop("available")

        bot_username = d.pop("bot_username", UNSET)

        send_to = d.pop("send_to", UNSET)

        channel_link_list_telegram = cls(
            available=available,
            bot_username=bot_username,
            send_to=send_to,
        )

        channel_link_list_telegram.additional_properties = d
        return channel_link_list_telegram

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
