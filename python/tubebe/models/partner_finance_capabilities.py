# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.partner_finance_capabilities_product_types_item import (
    PartnerFinanceCapabilitiesProductTypesItem,
    check_partner_finance_capabilities_product_types_item,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="PartnerFinanceCapabilities")


@_attrs_define
class PartnerFinanceCapabilities:
    """Never customer-level financial data."""

    product_types: list[PartnerFinanceCapabilitiesProductTypesItem] | Unset = UNSET
    jurisdictions: list[str] | Unset = UNSET
    risk_compliance_integration: bool | Unset = UNSET
    api_available: bool | Unset = UNSET
    licensed_entity: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        product_types: list[str] | Unset = UNSET
        if not isinstance(self.product_types, Unset):
            product_types = []
            for product_types_item_data in self.product_types:
                product_types_item: str = product_types_item_data
                product_types.append(product_types_item)

        jurisdictions: list[str] | Unset = UNSET
        if not isinstance(self.jurisdictions, Unset):
            jurisdictions = self.jurisdictions

        risk_compliance_integration = self.risk_compliance_integration

        api_available = self.api_available

        licensed_entity = self.licensed_entity

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if product_types is not UNSET:
            field_dict["product_types"] = product_types
        if jurisdictions is not UNSET:
            field_dict["jurisdictions"] = jurisdictions
        if risk_compliance_integration is not UNSET:
            field_dict["risk_compliance_integration"] = risk_compliance_integration
        if api_available is not UNSET:
            field_dict["api_available"] = api_available
        if licensed_entity is not UNSET:
            field_dict["licensed_entity"] = licensed_entity

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        _product_types = d.pop("product_types", UNSET)
        product_types: list[PartnerFinanceCapabilitiesProductTypesItem] | Unset = UNSET
        if _product_types is not UNSET:
            product_types = []
            for product_types_item_data in _product_types:
                product_types_item = (
                    check_partner_finance_capabilities_product_types_item(
                        product_types_item_data
                    )
                )

                product_types.append(product_types_item)

        jurisdictions = cast(list[str], d.pop("jurisdictions", UNSET))

        risk_compliance_integration = d.pop("risk_compliance_integration", UNSET)

        api_available = d.pop("api_available", UNSET)

        licensed_entity = d.pop("licensed_entity", UNSET)

        partner_finance_capabilities = cls(
            product_types=product_types,
            jurisdictions=jurisdictions,
            risk_compliance_integration=risk_compliance_integration,
            api_available=api_available,
            licensed_entity=licensed_entity,
        )

        return partner_finance_capabilities
