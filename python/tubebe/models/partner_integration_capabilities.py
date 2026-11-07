# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.industry import Industry, check_industry
from ..models.partner_integration_capabilities_engineers_band import (
    PartnerIntegrationCapabilitiesEngineersBand,
    check_partner_integration_capabilities_engineers_band,
)
from ..models.partner_integration_capabilities_implementation_capacity_band import (
    PartnerIntegrationCapabilitiesImplementationCapacityBand,
    check_partner_integration_capabilities_implementation_capacity_band,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="PartnerIntegrationCapabilities")


@_attrs_define
class PartnerIntegrationCapabilities:
    certified_platforms: str | Unset = UNSET
    """ Plain text. """
    engineers_band: PartnerIntegrationCapabilitiesEngineersBand | Unset = UNSET
    implementation_capacity_band: (
        PartnerIntegrationCapabilitiesImplementationCapacityBand | Unset
    ) = UNSET
    """ Implementations per quarter. """
    countries: list[str] | Unset = UNSET
    vertical_experience: list[Industry] | Unset = UNSET
    managed_support: bool | Unset = UNSET
    case_studies_url: str | Unset = UNSET
    """ An https URL with a DNS host name (no IP literal, no internationalised or punycode label, no user
    information, no port). """

    def to_dict(self) -> dict[str, Any]:
        certified_platforms = self.certified_platforms

        engineers_band: str | Unset = UNSET
        if not isinstance(self.engineers_band, Unset):
            engineers_band = self.engineers_band

        implementation_capacity_band: str | Unset = UNSET
        if not isinstance(self.implementation_capacity_band, Unset):
            implementation_capacity_band = self.implementation_capacity_band

        countries: list[str] | Unset = UNSET
        if not isinstance(self.countries, Unset):
            countries = self.countries

        vertical_experience: list[str] | Unset = UNSET
        if not isinstance(self.vertical_experience, Unset):
            vertical_experience = []
            for vertical_experience_item_data in self.vertical_experience:
                vertical_experience_item: str = vertical_experience_item_data
                vertical_experience.append(vertical_experience_item)

        managed_support = self.managed_support

        case_studies_url = self.case_studies_url

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if certified_platforms is not UNSET:
            field_dict["certified_platforms"] = certified_platforms
        if engineers_band is not UNSET:
            field_dict["engineers_band"] = engineers_band
        if implementation_capacity_band is not UNSET:
            field_dict["implementation_capacity_band"] = implementation_capacity_band
        if countries is not UNSET:
            field_dict["countries"] = countries
        if vertical_experience is not UNSET:
            field_dict["vertical_experience"] = vertical_experience
        if managed_support is not UNSET:
            field_dict["managed_support"] = managed_support
        if case_studies_url is not UNSET:
            field_dict["case_studies_url"] = case_studies_url

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        certified_platforms = d.pop("certified_platforms", UNSET)

        _engineers_band = d.pop("engineers_band", UNSET)
        engineers_band: PartnerIntegrationCapabilitiesEngineersBand | Unset
        if isinstance(_engineers_band, Unset):
            engineers_band = UNSET
        else:
            engineers_band = check_partner_integration_capabilities_engineers_band(
                _engineers_band
            )

        _implementation_capacity_band = d.pop("implementation_capacity_band", UNSET)
        implementation_capacity_band: (
            PartnerIntegrationCapabilitiesImplementationCapacityBand | Unset
        )
        if isinstance(_implementation_capacity_band, Unset):
            implementation_capacity_band = UNSET
        else:
            implementation_capacity_band = (
                check_partner_integration_capabilities_implementation_capacity_band(
                    _implementation_capacity_band
                )
            )

        countries = cast(list[str], d.pop("countries", UNSET))

        _vertical_experience = d.pop("vertical_experience", UNSET)
        vertical_experience: list[Industry] | Unset = UNSET
        if _vertical_experience is not UNSET:
            vertical_experience = []
            for vertical_experience_item_data in _vertical_experience:
                vertical_experience_item = check_industry(vertical_experience_item_data)

                vertical_experience.append(vertical_experience_item)

        managed_support = d.pop("managed_support", UNSET)

        case_studies_url = d.pop("case_studies_url", UNSET)

        partner_integration_capabilities = cls(
            certified_platforms=certified_platforms,
            engineers_band=engineers_band,
            implementation_capacity_band=implementation_capacity_band,
            countries=countries,
            vertical_experience=vertical_experience,
            managed_support=managed_support,
            case_studies_url=case_studies_url,
        )

        return partner_integration_capabilities
