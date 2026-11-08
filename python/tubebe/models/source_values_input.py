# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.source_values_input_codes import SourceValuesInputCodes


T = TypeVar("T", bound="SourceValuesInput")


@_attrs_define
class SourceValuesInput:
    """What the source system said, sent by a connector beside the canonical fields. Needs the Tubebe-Connection header
    naming the connection that relays it (422 needs_tubebe_connection); while connector_kit_enabled is off for your
    organisation it is refused as unknown_field. At least one value (at_least_one_value).

    """

    status: str | Unset = UNSET
    status_description: str | Unset = UNSET
    codes: SourceValuesInputCodes | Unset = UNSET
    occurred_at_local: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        status = self.status

        status_description = self.status_description

        codes: dict[str, Any] | Unset = UNSET
        if not isinstance(self.codes, Unset):
            codes = self.codes.to_dict()

        occurred_at_local = self.occurred_at_local

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if status is not UNSET:
            field_dict["status"] = status
        if status_description is not UNSET:
            field_dict["status_description"] = status_description
        if codes is not UNSET:
            field_dict["codes"] = codes
        if occurred_at_local is not UNSET:
            field_dict["occurred_at_local"] = occurred_at_local

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.source_values_input_codes import (
            SourceValuesInputCodes,
        )

        d = dict(src_dict)
        status = d.pop("status", UNSET)

        status_description = d.pop("status_description", UNSET)

        _codes = d.pop("codes", UNSET)
        codes: SourceValuesInputCodes | Unset
        if isinstance(_codes, Unset):
            codes = UNSET
        else:
            codes = SourceValuesInputCodes.from_dict(_codes)

        occurred_at_local = d.pop("occurred_at_local", UNSET)

        source_values_input = cls(
            status=status,
            status_description=status_description,
            codes=codes,
            occurred_at_local=occurred_at_local,
        )

        return source_values_input
