# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import (
    TYPE_CHECKING,
    Any,
    Literal,
    TypeVar,
    cast,
)

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

if TYPE_CHECKING:
    from ..models.channel_link import ChannelLink
    from ..models.channel_link_list_telegram import ChannelLinkListTelegram
    from ..models.channel_link_list_whatsapp import ChannelLinkListWhatsapp


T = TypeVar("T", bound="ChannelLinkList")


@_attrs_define
class ChannelLinkList:
    object_: Literal["list"]
    data: list[ChannelLink]
    has_more: bool
    whatsapp: ChannelLinkListWhatsapp
    telegram: ChannelLinkListTelegram
    """ Telegram: whether a code can be requested for this organisation now (linking enabled for the organisation
    and the bot configured), and the bot to send it to. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_

        data = []
        for data_item_data in self.data:
            data_item = data_item_data.to_dict()
            data.append(data_item)

        has_more = self.has_more

        whatsapp = self.whatsapp.to_dict()

        telegram = self.telegram.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "data": data,
                "has_more": has_more,
                "whatsapp": whatsapp,
                "telegram": telegram,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.channel_link import ChannelLink
        from ..models.channel_link_list_telegram import (
            ChannelLinkListTelegram,
        )
        from ..models.channel_link_list_whatsapp import (
            ChannelLinkListWhatsapp,
        )

        d = dict(src_dict)
        object_ = cast(Literal["list"], d.pop("object"))
        if object_ != "list":
            raise ValueError(f"object must match const 'list', got '{object_}'")

        data = []
        _data = d.pop("data")
        for data_item_data in _data:
            data_item = ChannelLink.from_dict(data_item_data)

            data.append(data_item)

        has_more = d.pop("has_more")

        whatsapp = ChannelLinkListWhatsapp.from_dict(d.pop("whatsapp"))

        telegram = ChannelLinkListTelegram.from_dict(d.pop("telegram"))

        channel_link_list = cls(
            object_=object_,
            data=data,
            has_more=has_more,
            whatsapp=whatsapp,
            telegram=telegram,
        )

        channel_link_list.additional_properties = d
        return channel_link_list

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
