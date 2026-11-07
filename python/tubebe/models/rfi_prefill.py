# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

if TYPE_CHECKING:
    from ..models.rfi_prefill_numbers import RfiPrefillNumbers
    from ..models.rfi_prefill_organization import RfiPrefillOrganization


T = TypeVar("T", bound="RfiPrefill")


@_attrs_define
class RfiPrefill:
    """What the Join request already says, to offer as defaults (never an answer until saved)."""

    organization: RfiPrefillOrganization
    numbers: RfiPrefillNumbers
    """ By role, then by the RFI number field: the Join Step 3 measure that answers it. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        organization = self.organization.to_dict()

        numbers = self.numbers.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "organization": organization,
                "numbers": numbers,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.rfi_prefill_numbers import RfiPrefillNumbers
        from ..models.rfi_prefill_organization import (
            RfiPrefillOrganization,
        )

        d = dict(src_dict)
        organization = RfiPrefillOrganization.from_dict(d.pop("organization"))

        numbers = RfiPrefillNumbers.from_dict(d.pop("numbers"))

        rfi_prefill = cls(
            organization=organization,
            numbers=numbers,
        )

        rfi_prefill.additional_properties = d
        return rfi_prefill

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
