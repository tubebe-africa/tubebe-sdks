# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

T = TypeVar("T", bound="ApprovalPayloadType0")


@_attrs_define
class ApprovalPayloadType0:
    """The request body the operation must receive (null when it takes none), as the approver sees it: C0 to C2 values only
    (DS-207). A body field the operation's contract classes secret, C3 or C4 (the M-Pesa phone of a payment
    destination), and, when your organisation is a sole trader, a field raised to C3 for one (a destination's
    display_name and bank account_number), is masked: a phone or number becomes <field>_last3 (its last three
    characters, for example identifiers.mpesa_phone_last3), anything else is left out. The call must still carry the
    full approved values: the approval is bound to the full body by a keyed digest, so any other value is refused (409
    approval_mismatch).

    """

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        approval_payload_type_0 = cls()

        approval_payload_type_0.additional_properties = d
        return approval_payload_type_0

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
