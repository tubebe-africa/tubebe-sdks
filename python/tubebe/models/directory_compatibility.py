# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.capability import Capability, check_capability
from ..types import UNSET, Unset

T = TypeVar("T", bound="DirectoryCompatibility")


@_attrs_define
class DirectoryCompatibility:
    capability: Capability
    """ A Tubebe capability a solution works with. `traceability` is lots, consignments, compliance credentials and
    cold chain. """
    api_version: str | Unset = UNSET
    notes: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        capability: str = self.capability

        api_version = self.api_version

        notes = self.notes

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "capability": capability,
            }
        )
        if api_version is not UNSET:
            field_dict["api_version"] = api_version
        if notes is not UNSET:
            field_dict["notes"] = notes

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        capability = check_capability(d.pop("capability"))

        api_version = d.pop("api_version", UNSET)

        notes = d.pop("notes", UNSET)

        directory_compatibility = cls(
            capability=capability,
            api_version=api_version,
            notes=notes,
        )

        return directory_compatibility
