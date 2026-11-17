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

from ..models.channel_link_provider import (
    ChannelLinkProvider,
    check_channel_link_provider,
)
from ..models.channel_link_state import ChannelLinkState, check_channel_link_state

T = TypeVar("T", bound="ChannelLink")


@_attrs_define
class ChannelLink:
    """One messaging account (WhatsApp or Telegram) linked to a person's membership of an organisation."""

    id: str
    object_: Literal["channel_link"]
    provider: ChannelLinkProvider
    state: ChannelLinkState
    """ suspended: the account was linked to another person since (the newer link wins). """
    account_hint: None | str
    """ The last three digits of a phone-based account (WhatsApp), masked; null for other account kinds (a Telegram
    account has no hint). Never the full identifier. """
    linked_at: datetime.datetime
    last_seen_at: datetime.datetime | None
    revoked_at: datetime.datetime | None
    notifications_enabled: bool
    """ Whether the person receives proactive order notices (accepted, rejected, delivered) on this account. Changed
    only in the chat: STOP turns them off, START on. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        object_ = self.object_

        provider: str = self.provider

        state: str = self.state

        account_hint: None | str
        account_hint = self.account_hint

        linked_at = self.linked_at.isoformat()

        last_seen_at: None | str
        if isinstance(self.last_seen_at, datetime.datetime):
            last_seen_at = self.last_seen_at.isoformat()
        else:
            last_seen_at = self.last_seen_at

        revoked_at: None | str
        if isinstance(self.revoked_at, datetime.datetime):
            revoked_at = self.revoked_at.isoformat()
        else:
            revoked_at = self.revoked_at

        notifications_enabled = self.notifications_enabled

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "object": object_,
                "provider": provider,
                "state": state,
                "account_hint": account_hint,
                "linked_at": linked_at,
                "last_seen_at": last_seen_at,
                "revoked_at": revoked_at,
                "notifications_enabled": notifications_enabled,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        object_ = cast(Literal["channel_link"], d.pop("object"))
        if object_ != "channel_link":
            raise ValueError(f"object must match const 'channel_link', got '{object_}'")

        provider = check_channel_link_provider(d.pop("provider"))

        state = check_channel_link_state(d.pop("state"))

        def _parse_account_hint(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        account_hint = _parse_account_hint(d.pop("account_hint"))

        linked_at = datetime.datetime.fromisoformat(d.pop("linked_at"))

        def _parse_last_seen_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_seen_at_type_0 = datetime.datetime.fromisoformat(data)

                return last_seen_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        last_seen_at = _parse_last_seen_at(d.pop("last_seen_at"))

        def _parse_revoked_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                revoked_at_type_0 = datetime.datetime.fromisoformat(data)

                return revoked_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        revoked_at = _parse_revoked_at(d.pop("revoked_at"))

        notifications_enabled = d.pop("notifications_enabled")

        channel_link = cls(
            id=id,
            object_=object_,
            provider=provider,
            state=state,
            account_hint=account_hint,
            linked_at=linked_at,
            last_seen_at=last_seen_at,
            revoked_at=revoked_at,
            notifications_enabled=notifications_enabled,
        )

        channel_link.additional_properties = d
        return channel_link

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
