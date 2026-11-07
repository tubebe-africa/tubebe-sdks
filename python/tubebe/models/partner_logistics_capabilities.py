# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.partner_logistics_capabilities_software_types_item import (
    PartnerLogisticsCapabilitiesSoftwareTypesItem,
    check_partner_logistics_capabilities_software_types_item,
)
from ..models.partner_logistics_capabilities_transaction_capacity_band import (
    PartnerLogisticsCapabilitiesTransactionCapacityBand,
    check_partner_logistics_capabilities_transaction_capacity_band,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="PartnerLogisticsCapabilities")


@_attrs_define
class PartnerLogisticsCapabilities:
    software_types: list[PartnerLogisticsCapabilitiesSoftwareTypesItem] | Unset = UNSET
    api_available: bool | Unset = UNSET
    service_area_countries: list[str] | Unset = UNSET
    transaction_capacity_band: (
        PartnerLogisticsCapabilitiesTransactionCapacityBand | Unset
    ) = UNSET
    """ Transactions per month. """
    proof_of_delivery_integration: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        software_types: list[str] | Unset = UNSET
        if not isinstance(self.software_types, Unset):
            software_types = []
            for software_types_item_data in self.software_types:
                software_types_item: str = software_types_item_data
                software_types.append(software_types_item)

        api_available = self.api_available

        service_area_countries: list[str] | Unset = UNSET
        if not isinstance(self.service_area_countries, Unset):
            service_area_countries = self.service_area_countries

        transaction_capacity_band: str | Unset = UNSET
        if not isinstance(self.transaction_capacity_band, Unset):
            transaction_capacity_band = self.transaction_capacity_band

        proof_of_delivery_integration = self.proof_of_delivery_integration

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if software_types is not UNSET:
            field_dict["software_types"] = software_types
        if api_available is not UNSET:
            field_dict["api_available"] = api_available
        if service_area_countries is not UNSET:
            field_dict["service_area_countries"] = service_area_countries
        if transaction_capacity_band is not UNSET:
            field_dict["transaction_capacity_band"] = transaction_capacity_band
        if proof_of_delivery_integration is not UNSET:
            field_dict["proof_of_delivery_integration"] = proof_of_delivery_integration

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        _software_types = d.pop("software_types", UNSET)
        software_types: list[PartnerLogisticsCapabilitiesSoftwareTypesItem] | Unset = (
            UNSET
        )
        if _software_types is not UNSET:
            software_types = []
            for software_types_item_data in _software_types:
                software_types_item = (
                    check_partner_logistics_capabilities_software_types_item(
                        software_types_item_data
                    )
                )

                software_types.append(software_types_item)

        api_available = d.pop("api_available", UNSET)

        service_area_countries = cast(list[str], d.pop("service_area_countries", UNSET))

        _transaction_capacity_band = d.pop("transaction_capacity_band", UNSET)
        transaction_capacity_band: (
            PartnerLogisticsCapabilitiesTransactionCapacityBand | Unset
        )
        if isinstance(_transaction_capacity_band, Unset):
            transaction_capacity_band = UNSET
        else:
            transaction_capacity_band = (
                check_partner_logistics_capabilities_transaction_capacity_band(
                    _transaction_capacity_band
                )
            )

        proof_of_delivery_integration = d.pop("proof_of_delivery_integration", UNSET)

        partner_logistics_capabilities = cls(
            software_types=software_types,
            api_available=api_available,
            service_area_countries=service_area_countries,
            transaction_capacity_band=transaction_capacity_band,
            proof_of_delivery_integration=proof_of_delivery_integration,
        )

        return partner_logistics_capabilities
