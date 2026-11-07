# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.health_product_input_category import (
    HealthProductInputCategory,
    check_health_product_input_category,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="HealthProductInput")


@_attrs_define
class HealthProductInput:
    category: HealthProductInputCategory | Unset = UNSET
    """ Required when the product becomes a health product. """
    ppb_registration_number: str | Unset = UNSET
    ppb_retention_number: str | Unset = UNSET
    inn: str | Unset = UNSET
    atc_code: str | Unset = UNSET
    marketing_authorization_holder: str | Unset = UNSET
    local_technical_representative: str | Unset = UNSET
    keml: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        category: str | Unset = UNSET
        if not isinstance(self.category, Unset):
            category = self.category

        ppb_registration_number = self.ppb_registration_number

        ppb_retention_number = self.ppb_retention_number

        inn = self.inn

        atc_code = self.atc_code

        marketing_authorization_holder = self.marketing_authorization_holder

        local_technical_representative = self.local_technical_representative

        keml = self.keml

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if category is not UNSET:
            field_dict["category"] = category
        if ppb_registration_number is not UNSET:
            field_dict["ppb_registration_number"] = ppb_registration_number
        if ppb_retention_number is not UNSET:
            field_dict["ppb_retention_number"] = ppb_retention_number
        if inn is not UNSET:
            field_dict["inn"] = inn
        if atc_code is not UNSET:
            field_dict["atc_code"] = atc_code
        if marketing_authorization_holder is not UNSET:
            field_dict["marketing_authorization_holder"] = (
                marketing_authorization_holder
            )
        if local_technical_representative is not UNSET:
            field_dict["local_technical_representative"] = (
                local_technical_representative
            )
        if keml is not UNSET:
            field_dict["keml"] = keml

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        _category = d.pop("category", UNSET)
        category: HealthProductInputCategory | Unset
        if isinstance(_category, Unset):
            category = UNSET
        else:
            category = check_health_product_input_category(_category)

        ppb_registration_number = d.pop("ppb_registration_number", UNSET)

        ppb_retention_number = d.pop("ppb_retention_number", UNSET)

        inn = d.pop("inn", UNSET)

        atc_code = d.pop("atc_code", UNSET)

        marketing_authorization_holder = d.pop("marketing_authorization_holder", UNSET)

        local_technical_representative = d.pop("local_technical_representative", UNSET)

        keml = d.pop("keml", UNSET)

        health_product_input = cls(
            category=category,
            ppb_registration_number=ppb_registration_number,
            ppb_retention_number=ppb_retention_number,
            inn=inn,
            atc_code=atc_code,
            marketing_authorization_holder=marketing_authorization_holder,
            local_technical_representative=local_technical_representative,
            keml=keml,
        )

        return health_product_input
