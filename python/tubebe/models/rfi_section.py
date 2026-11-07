# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.rfi_role import RfiRole, check_rfi_role

if TYPE_CHECKING:
    from ..models.rfi_feature_question import RfiFeatureQuestion
    from ..models.rfi_number_question import RfiNumberQuestion
    from ..models.rfi_section_subtype import RfiSectionSubtype


T = TypeVar("T", bound="RfiSection")


@_attrs_define
class RfiSection:
    role: RfiRole
    """ A role the RFI asks about (Join's stakeholder roles, without "other"). """
    label: str
    covers: str
    group: str
    invitation_only: bool
    subtype: RfiSectionSubtype
    numbers: list[RfiNumberQuestion]
    amounts: list[RfiNumberQuestion]
    features: list[RfiFeatureQuestion]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        role: str = self.role

        label = self.label

        covers = self.covers

        group = self.group

        invitation_only = self.invitation_only

        subtype = self.subtype.to_dict()

        numbers = []
        for numbers_item_data in self.numbers:
            numbers_item = numbers_item_data.to_dict()
            numbers.append(numbers_item)

        amounts = []
        for amounts_item_data in self.amounts:
            amounts_item = amounts_item_data.to_dict()
            amounts.append(amounts_item)

        features = []
        for features_item_data in self.features:
            features_item = features_item_data.to_dict()
            features.append(features_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "role": role,
                "label": label,
                "covers": covers,
                "group": group,
                "invitation_only": invitation_only,
                "subtype": subtype,
                "numbers": numbers,
                "amounts": amounts,
                "features": features,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.rfi_feature_question import RfiFeatureQuestion
        from ..models.rfi_number_question import RfiNumberQuestion
        from ..models.rfi_section_subtype import RfiSectionSubtype

        d = dict(src_dict)
        role = check_rfi_role(d.pop("role"))

        label = d.pop("label")

        covers = d.pop("covers")

        group = d.pop("group")

        invitation_only = d.pop("invitation_only")

        subtype = RfiSectionSubtype.from_dict(d.pop("subtype"))

        numbers = []
        _numbers = d.pop("numbers")
        for numbers_item_data in _numbers:
            numbers_item = RfiNumberQuestion.from_dict(numbers_item_data)

            numbers.append(numbers_item)

        amounts = []
        _amounts = d.pop("amounts")
        for amounts_item_data in _amounts:
            amounts_item = RfiNumberQuestion.from_dict(amounts_item_data)

            amounts.append(amounts_item)

        features = []
        _features = d.pop("features")
        for features_item_data in _features:
            features_item = RfiFeatureQuestion.from_dict(features_item_data)

            features.append(features_item)

        rfi_section = cls(
            role=role,
            label=label,
            covers=covers,
            group=group,
            invitation_only=invitation_only,
            subtype=subtype,
            numbers=numbers,
            amounts=amounts,
            features=features,
        )

        rfi_section.additional_properties = d
        return rfi_section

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
