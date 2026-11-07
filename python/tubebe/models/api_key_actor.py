# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.api_key_actor_kind import ApiKeyActorKind, check_api_key_actor_kind

T = TypeVar("T", bound="ApiKeyActor")


@_attrs_define
class ApiKeyActor:
    """Who made or ended a key: a member of your organisation (member_id), the developer portal (a sandbox kit's key),
    Tubebe (an operator's revocation) or expiry (a rolled key's overlap ended).

    """

    kind: ApiKeyActorKind
    member_id: None | str
    """ The member, when kind is member. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        kind: str = self.kind

        member_id: None | str
        member_id = self.member_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "kind": kind,
                "member_id": member_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        kind = check_api_key_actor_kind(d.pop("kind"))

        def _parse_member_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        member_id = _parse_member_id(d.pop("member_id"))

        api_key_actor = cls(
            kind=kind,
            member_id=member_id,
        )

        api_key_actor.additional_properties = d
        return api_key_actor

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
