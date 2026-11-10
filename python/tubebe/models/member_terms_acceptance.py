# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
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
    from ..models.member_terms_acceptance_accepted_item import (
        MemberTermsAcceptanceAcceptedItem,
    )


T = TypeVar("T", bound="MemberTermsAcceptance")


@_attrs_define
class MemberTermsAcceptance:
    object_: Literal["terms_acceptance"]
    accepted_at: datetime.datetime
    accepted: list[MemberTermsAcceptanceAcceptedItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_

        accepted_at = self.accepted_at.isoformat()

        accepted = []
        for accepted_item_data in self.accepted:
            accepted_item = accepted_item_data.to_dict()
            accepted.append(accepted_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "accepted_at": accepted_at,
                "accepted": accepted,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.member_terms_acceptance_accepted_item import (
            MemberTermsAcceptanceAcceptedItem,
        )

        d = dict(src_dict)
        object_ = cast(Literal["terms_acceptance"], d.pop("object"))
        if object_ != "terms_acceptance":
            raise ValueError(
                f"object must match const 'terms_acceptance', got '{object_}'"
            )

        accepted_at = datetime.datetime.fromisoformat(d.pop("accepted_at"))

        accepted = []
        _accepted = d.pop("accepted")
        for accepted_item_data in _accepted:
            accepted_item = MemberTermsAcceptanceAcceptedItem.from_dict(
                accepted_item_data
            )

            accepted.append(accepted_item)

        member_terms_acceptance = cls(
            object_=object_,
            accepted_at=accepted_at,
            accepted=accepted,
        )

        member_terms_acceptance.additional_properties = d
        return member_terms_acceptance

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
