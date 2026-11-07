# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.health_product_category import (
    HealthProductCategory,
    check_health_product_category,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="HealthProduct")


@_attrs_define
class HealthProduct:
    """PPB product master data of a health product and technology (HPT; PPB CEO/EIU/STD/001 Annex I). A product with it is
    an HPT: its stock movements (except counts) and despatch lines carry a batch (GS1 AI 10: 1 to 20 characters of set
    82) and an expiry date, a shipment carrying an open HPT order line declares its lines, and it always has a GTIN.

    """

    category: HealthProductCategory
    """ The HPT types the PPB standard covers (s1.2); cosmetic means a cosmetic with medical claims, ivd an in-vitro
    diagnostic. """
    ppb_registration_number: str | Unset = UNSET
    """ The PPB product registration number. """
    ppb_retention_number: str | Unset = UNSET
    """ The PPB retention (annual) number. """
    inn: str | Unset = UNSET
    """ International non-proprietary name of the active ingredient(s). """
    atc_code: str | Unset = UNSET
    """ WHO Anatomical Therapeutic Chemical code, at any level. """
    marketing_authorization_holder: str | Unset = UNSET
    """ The marketing authorisation holder (MAH). """
    local_technical_representative: str | Unset = UNSET
    """ The local technical representative (LTR) in Kenya. """
    keml: bool | Unset = UNSET
    """ On the Kenya Essential Medicines List. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        category: str = self.category

        ppb_registration_number = self.ppb_registration_number

        ppb_retention_number = self.ppb_retention_number

        inn = self.inn

        atc_code = self.atc_code

        marketing_authorization_holder = self.marketing_authorization_holder

        local_technical_representative = self.local_technical_representative

        keml = self.keml

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "category": category,
            }
        )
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
        category = check_health_product_category(d.pop("category"))

        ppb_registration_number = d.pop("ppb_registration_number", UNSET)

        ppb_retention_number = d.pop("ppb_retention_number", UNSET)

        inn = d.pop("inn", UNSET)

        atc_code = d.pop("atc_code", UNSET)

        marketing_authorization_holder = d.pop("marketing_authorization_holder", UNSET)

        local_technical_representative = d.pop("local_technical_representative", UNSET)

        keml = d.pop("keml", UNSET)

        health_product = cls(
            category=category,
            ppb_registration_number=ppb_registration_number,
            ppb_retention_number=ppb_retention_number,
            inn=inn,
            atc_code=atc_code,
            marketing_authorization_holder=marketing_authorization_holder,
            local_technical_representative=local_technical_representative,
            keml=keml,
        )

        health_product.additional_properties = d
        return health_product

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
