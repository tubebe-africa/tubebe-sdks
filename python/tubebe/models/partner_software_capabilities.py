# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.partner_software_capabilities_active_customers_band import (
    PartnerSoftwareCapabilitiesActiveCustomersBand,
    check_partner_software_capabilities_active_customers_band,
)
from ..models.partner_software_capabilities_deployment_models_item import (
    PartnerSoftwareCapabilitiesDeploymentModelsItem,
    check_partner_software_capabilities_deployment_models_item,
)
from ..models.partner_software_capabilities_product_categories_item import (
    PartnerSoftwareCapabilitiesProductCategoriesItem,
    check_partner_software_capabilities_product_categories_item,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="PartnerSoftwareCapabilities")


@_attrs_define
class PartnerSoftwareCapabilities:
    product_categories: (
        list[PartnerSoftwareCapabilitiesProductCategoriesItem] | Unset
    ) = UNSET
    deployment_models: list[PartnerSoftwareCapabilitiesDeploymentModelsItem] | Unset = (
        UNSET
    )
    api_available: bool | Unset = UNSET
    webhooks_available: bool | Unset = UNSET
    active_customers_band: PartnerSoftwareCapabilitiesActiveCustomersBand | Unset = (
        UNSET
    )
    current_integrations: str | Unset = UNSET
    """ Plain text. """
    sandbox_url: str | Unset = UNSET
    """ An https URL with a DNS host name (no IP literal, no internationalised or punycode label, no user
    information, no port). """

    def to_dict(self) -> dict[str, Any]:
        product_categories: list[str] | Unset = UNSET
        if not isinstance(self.product_categories, Unset):
            product_categories = []
            for product_categories_item_data in self.product_categories:
                product_categories_item: str = product_categories_item_data
                product_categories.append(product_categories_item)

        deployment_models: list[str] | Unset = UNSET
        if not isinstance(self.deployment_models, Unset):
            deployment_models = []
            for deployment_models_item_data in self.deployment_models:
                deployment_models_item: str = deployment_models_item_data
                deployment_models.append(deployment_models_item)

        api_available = self.api_available

        webhooks_available = self.webhooks_available

        active_customers_band: str | Unset = UNSET
        if not isinstance(self.active_customers_band, Unset):
            active_customers_band = self.active_customers_band

        current_integrations = self.current_integrations

        sandbox_url = self.sandbox_url

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if product_categories is not UNSET:
            field_dict["product_categories"] = product_categories
        if deployment_models is not UNSET:
            field_dict["deployment_models"] = deployment_models
        if api_available is not UNSET:
            field_dict["api_available"] = api_available
        if webhooks_available is not UNSET:
            field_dict["webhooks_available"] = webhooks_available
        if active_customers_band is not UNSET:
            field_dict["active_customers_band"] = active_customers_band
        if current_integrations is not UNSET:
            field_dict["current_integrations"] = current_integrations
        if sandbox_url is not UNSET:
            field_dict["sandbox_url"] = sandbox_url

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        _product_categories = d.pop("product_categories", UNSET)
        product_categories: (
            list[PartnerSoftwareCapabilitiesProductCategoriesItem] | Unset
        ) = UNSET
        if _product_categories is not UNSET:
            product_categories = []
            for product_categories_item_data in _product_categories:
                product_categories_item = (
                    check_partner_software_capabilities_product_categories_item(
                        product_categories_item_data
                    )
                )

                product_categories.append(product_categories_item)

        _deployment_models = d.pop("deployment_models", UNSET)
        deployment_models: (
            list[PartnerSoftwareCapabilitiesDeploymentModelsItem] | Unset
        ) = UNSET
        if _deployment_models is not UNSET:
            deployment_models = []
            for deployment_models_item_data in _deployment_models:
                deployment_models_item = (
                    check_partner_software_capabilities_deployment_models_item(
                        deployment_models_item_data
                    )
                )

                deployment_models.append(deployment_models_item)

        api_available = d.pop("api_available", UNSET)

        webhooks_available = d.pop("webhooks_available", UNSET)

        _active_customers_band = d.pop("active_customers_band", UNSET)
        active_customers_band: PartnerSoftwareCapabilitiesActiveCustomersBand | Unset
        if isinstance(_active_customers_band, Unset):
            active_customers_band = UNSET
        else:
            active_customers_band = (
                check_partner_software_capabilities_active_customers_band(
                    _active_customers_band
                )
            )

        current_integrations = d.pop("current_integrations", UNSET)

        sandbox_url = d.pop("sandbox_url", UNSET)

        partner_software_capabilities = cls(
            product_categories=product_categories,
            deployment_models=deployment_models,
            api_available=api_available,
            webhooks_available=webhooks_available,
            active_customers_band=active_customers_band,
            current_integrations=current_integrations,
            sandbox_url=sandbox_url,
        )

        return partner_software_capabilities
