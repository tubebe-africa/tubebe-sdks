# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.partner_hardware_capabilities_device_types_item import (
    PartnerHardwareCapabilitiesDeviceTypesItem,
    check_partner_hardware_capabilities_device_types_item,
)
from ..models.partner_hardware_capabilities_integration_options_item import (
    PartnerHardwareCapabilitiesIntegrationOptionsItem,
    check_partner_hardware_capabilities_integration_options_item,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="PartnerHardwareCapabilities")


@_attrs_define
class PartnerHardwareCapabilities:
    device_types: list[PartnerHardwareCapabilitiesDeviceTypesItem] | Unset = UNSET
    brands_authorisations: str | Unset = UNSET
    """ Brands carried and authorisations. Plain text. """
    support_countries: list[str] | Unset = UNSET
    integration_options: (
        list[PartnerHardwareCapabilitiesIntegrationOptionsItem] | Unset
    ) = UNSET
    """ none is exclusive. """
    warranty_offered: bool | Unset = UNSET
    field_service_available: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        device_types: list[str] | Unset = UNSET
        if not isinstance(self.device_types, Unset):
            device_types = []
            for device_types_item_data in self.device_types:
                device_types_item: str = device_types_item_data
                device_types.append(device_types_item)

        brands_authorisations = self.brands_authorisations

        support_countries: list[str] | Unset = UNSET
        if not isinstance(self.support_countries, Unset):
            support_countries = self.support_countries

        integration_options: list[str] | Unset = UNSET
        if not isinstance(self.integration_options, Unset):
            integration_options = []
            for integration_options_item_data in self.integration_options:
                integration_options_item: str = integration_options_item_data
                integration_options.append(integration_options_item)

        warranty_offered = self.warranty_offered

        field_service_available = self.field_service_available

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if device_types is not UNSET:
            field_dict["device_types"] = device_types
        if brands_authorisations is not UNSET:
            field_dict["brands_authorisations"] = brands_authorisations
        if support_countries is not UNSET:
            field_dict["support_countries"] = support_countries
        if integration_options is not UNSET:
            field_dict["integration_options"] = integration_options
        if warranty_offered is not UNSET:
            field_dict["warranty_offered"] = warranty_offered
        if field_service_available is not UNSET:
            field_dict["field_service_available"] = field_service_available

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        _device_types = d.pop("device_types", UNSET)
        device_types: list[PartnerHardwareCapabilitiesDeviceTypesItem] | Unset = UNSET
        if _device_types is not UNSET:
            device_types = []
            for device_types_item_data in _device_types:
                device_types_item = (
                    check_partner_hardware_capabilities_device_types_item(
                        device_types_item_data
                    )
                )

                device_types.append(device_types_item)

        brands_authorisations = d.pop("brands_authorisations", UNSET)

        support_countries = cast(list[str], d.pop("support_countries", UNSET))

        _integration_options = d.pop("integration_options", UNSET)
        integration_options: (
            list[PartnerHardwareCapabilitiesIntegrationOptionsItem] | Unset
        ) = UNSET
        if _integration_options is not UNSET:
            integration_options = []
            for integration_options_item_data in _integration_options:
                integration_options_item = (
                    check_partner_hardware_capabilities_integration_options_item(
                        integration_options_item_data
                    )
                )

                integration_options.append(integration_options_item)

        warranty_offered = d.pop("warranty_offered", UNSET)

        field_service_available = d.pop("field_service_available", UNSET)

        partner_hardware_capabilities = cls(
            device_types=device_types,
            brands_authorisations=brands_authorisations,
            support_countries=support_countries,
            integration_options=integration_options,
            warranty_offered=warranty_offered,
            field_service_available=field_service_available,
        )

        return partner_hardware_capabilities
