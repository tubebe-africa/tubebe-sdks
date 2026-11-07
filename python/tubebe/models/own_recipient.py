# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.grantee_kind import GranteeKind, check_grantee_kind
from ..models.own_recipient_status import OwnRecipientStatus, check_own_recipient_status
from ..models.purpose import Purpose, check_purpose

T = TypeVar("T", bound="OwnRecipient")


@_attrs_define
class OwnRecipient:
    """Your organisation's recipient registration, as Tubebe staff recorded it after KYB and licence checks: the kind of
    recipient, whether the registration is active (suspended: nothing can be read until Tubebe reactivates it;
    withdrawn: final), and the purposes it may receive. Never the licence reference or who verified it.

    """

    kind: GranteeKind
    status: OwnRecipientStatus
    purposes: list[Purpose]

    def to_dict(self) -> dict[str, Any]:
        kind: str = self.kind

        status: str = self.status

        purposes = []
        for purposes_item_data in self.purposes:
            purposes_item: str = purposes_item_data
            purposes.append(purposes_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "kind": kind,
                "status": status,
                "purposes": purposes,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        kind = check_grantee_kind(d.pop("kind"))

        status = check_own_recipient_status(d.pop("status"))

        purposes = []
        _purposes = d.pop("purposes")
        for purposes_item_data in _purposes:
            purposes_item = check_purpose(purposes_item_data)

            purposes.append(purposes_item)

        own_recipient = cls(
            kind=kind,
            status=status,
            purposes=purposes,
        )

        return own_recipient
