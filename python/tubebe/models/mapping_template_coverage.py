# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="MappingTemplateCoverage")


@_attrs_define
class MappingTemplateCoverage:
    mapped: list[str]
    """ Canonical fields carried as they are. """
    defaulted: list[str]
    """ Carried, with a default when absent. """
    computed: list[str]
    """ Carried through a reviewed code hook. """
    unsupported: list[str]
    """ Refused when present (dropped, and listed, only under allow_partial). """
    ignored: list[str]
    """ Let through unread, each with a reason. """
    targets_without_source: list[str]
    """ Target elements written from a constant. """
    critical_reviewed: list[str]
    """ Compliance-critical fields deliberately not carried, each reviewed. """
    not_certifiable: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        mapped = self.mapped

        defaulted = self.defaulted

        computed = self.computed

        unsupported = self.unsupported

        ignored = self.ignored

        targets_without_source = self.targets_without_source

        critical_reviewed = self.critical_reviewed

        not_certifiable = self.not_certifiable

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "mapped": mapped,
                "defaulted": defaulted,
                "computed": computed,
                "unsupported": unsupported,
                "ignored": ignored,
                "targets_without_source": targets_without_source,
                "critical_reviewed": critical_reviewed,
            }
        )
        if not_certifiable is not UNSET:
            field_dict["not_certifiable"] = not_certifiable

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        mapped = cast(list[str], d.pop("mapped"))

        defaulted = cast(list[str], d.pop("defaulted"))

        computed = cast(list[str], d.pop("computed"))

        unsupported = cast(list[str], d.pop("unsupported"))

        ignored = cast(list[str], d.pop("ignored"))

        targets_without_source = cast(list[str], d.pop("targets_without_source"))

        critical_reviewed = cast(list[str], d.pop("critical_reviewed"))

        not_certifiable = d.pop("not_certifiable", UNSET)

        mapping_template_coverage = cls(
            mapped=mapped,
            defaulted=defaulted,
            computed=computed,
            unsupported=unsupported,
            ignored=ignored,
            targets_without_source=targets_without_source,
            critical_reviewed=critical_reviewed,
            not_certifiable=not_certifiable,
        )

        mapping_template_coverage.additional_properties = d
        return mapping_template_coverage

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
