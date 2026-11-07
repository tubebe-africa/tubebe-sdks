# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.funding_method import FundingMethod, check_funding_method

T = TypeVar("T", bound="MethodOption")


@_attrs_define
class MethodOption:
    method: FundingMethod
    """ How a fee is paid (ADR-REV-02): it selects the rate row in the approved price version. Clients must tolerate
    new values. """
    available: bool
    """ Whether you may choose it now. """
    unavailable_reason: None | str
    """ mode_disabled (its feature flag is off: prepaid credits until the counsel and accountant memos, DS-017;
    netted fees only under controlled collection, DS-163), credit_not_approved (postpaid and threshold need
    contracted credit terms, ADR-REV-05), no_sponsor_agreement. Clients must tolerate new values. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        method: str = self.method

        available = self.available

        unavailable_reason: None | str
        unavailable_reason = self.unavailable_reason

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "method": method,
                "available": available,
                "unavailable_reason": unavailable_reason,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        method = check_funding_method(d.pop("method"))

        available = d.pop("available")

        def _parse_unavailable_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        unavailable_reason = _parse_unavailable_reason(d.pop("unavailable_reason"))

        method_option = cls(
            method=method,
            available=available,
            unavailable_reason=unavailable_reason,
        )

        method_option.additional_properties = d
        return method_option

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
