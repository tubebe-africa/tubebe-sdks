# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.rfi_role_answers_features_additional_property import (
    RfiRoleAnswersFeaturesAdditionalProperty,
    check_rfi_role_answers_features_additional_property,
)

T = TypeVar("T", bound="RfiRoleAnswersFeatures")


@_attrs_define
class RfiRoleAnswersFeatures:
    """yes, maybe or no (unanswered: no)."""

    additional_properties: dict[str, RfiRoleAnswersFeaturesAdditionalProperty] = (
        _attrs_field(init=False, factory=dict)
    )

    def to_dict(self) -> dict[str, Any]:

        field_dict: dict[str, Any] = {}
        for prop_name, prop in self.additional_properties.items():
            field_dict[prop_name] = prop

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        rfi_role_answers_features = cls()

        additional_properties = {}
        for prop_name, prop_dict in d.items():
            additional_property = check_rfi_role_answers_features_additional_property(
                prop_dict
            )

            additional_properties[prop_name] = additional_property

        rfi_role_answers_features.additional_properties = additional_properties
        return rfi_role_answers_features

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> RfiRoleAnswersFeaturesAdditionalProperty:
        return self.additional_properties[key]

    def __setitem__(
        self, key: str, value: RfiRoleAnswersFeaturesAdditionalProperty
    ) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
