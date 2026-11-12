# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.business_type import BusinessType, check_business_type
from ..models.monthly_orders_band import MonthlyOrdersBand, check_monthly_orders_band
from ..models.network_assistance_mode import (
    NetworkAssistanceMode,
    check_network_assistance_mode,
)
from ..models.network_channel import NetworkChannel, check_network_channel
from ..models.network_contact_channel import (
    NetworkContactChannel,
    check_network_contact_channel,
)
from ..models.network_export_source import (
    NetworkExportSource,
    check_network_export_source,
)
from ..models.network_goal import NetworkGoal, check_network_goal
from ..models.network_industry import NetworkIndustry, check_network_industry
from ..models.network_integration_method import (
    NetworkIntegrationMethod,
    check_network_integration_method,
)
from ..models.network_it_support import NetworkITSupport, check_network_it_support
from ..models.network_jurisdiction_level import (
    NetworkJurisdictionLevel,
    check_network_jurisdiction_level,
)
from ..models.network_mandate_area import NetworkMandateArea, check_network_mandate_area
from ..models.network_manual_gap import NetworkManualGap, check_network_manual_gap
from ..models.network_maturity import NetworkMaturity, check_network_maturity
from ..models.network_metric_band import NetworkMetricBand, check_network_metric_band
from ..models.network_regulated_service import (
    NetworkRegulatedService,
    check_network_regulated_service,
)
from ..models.network_request_create_source import (
    NetworkRequestCreateSource,
    check_network_request_create_source,
)
from ..models.network_sells import NetworkSells, check_network_sells
from ..models.network_size_band import NetworkSizeBand, check_network_size_band
from ..models.network_sources_from_kenyan_exporters import (
    NetworkSourcesFromKenyanExporters,
    check_network_sources_from_kenyan_exporters,
)
from ..models.network_stakeholder_role import (
    NetworkStakeholderRole,
    check_network_stakeholder_role,
)
from ..models.network_system_type import NetworkSystemType, check_network_system_type
from ..models.network_timeline import NetworkTimeline, check_network_timeline
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.network_metric import NetworkMetric


T = TypeVar("T", bound="NetworkRequestCreate")


@_attrs_define
class NetworkRequestCreate:
    """Version 2 sends stakeholder_roles (then contact_title is required); a version 1 body (business_type, areas_served,
    monthly_orders_band) is still accepted. The profile fields are NetworkProfile's.

    """

    legal_name: str
    """ The organisation's name. """
    country: str
    """ ISO 3166-1 alpha-2. Any country: organisations registered outside Kenya (an importer, distributor or
    retailer that buys from Kenyan exporters) may ask to join, and a person reviews every request. """
    contact_name: str
    contact_email: str
    consent: bool
    """ Consent to be contacted about this enquiry under the notice named by consent_text_version. """
    consent_text_version: str
    """ The requester notice the form showed: join-notice-2026-11-v4, join-notice-2026-11-v5 (or v6) when the
    request answers the overseas buyers' questions, or join-notice-2026-11-v6, which a request with
    exporter_confirmation_opt_in true must name. Any other version is refused (422 not_current). The request stores
    the SHA-256 of that version's text (agreement register gap G-e). """
    stakeholder_roles: list[NetworkStakeholderRole] | Unset = UNSET
    """ At least one role (or business_type); several are allowed. """
    primary_role: NetworkStakeholderRole | Unset = UNSET
    """ A role of the organisation (several may be selected). manufacturer; producer (farms, growers, processors);
    consolidator (buys from farmers or producers and consolidates); distributor; wholesaler; retailer (shops,
    supermarkets, pharmacies); exporter; importer; freight_forwarder (clearing and forwarding); warehouse;
    transport_3pl (transporters, fleets, third-party logistics); bank_lender (banks, SACCOs, microfinance, lenders);
    insurer; regulator; government; trade_body (standards, chambers, associations); auditor; other. Banks, lenders,
    insurers, regulators, government and trade bodies and auditors are reviewed by a person first (regulated
    review). importer, distributor and retailer include businesses abroad that buy from Kenyan exporters (an
    importer in the United Kingdom, a distributor in the Netherlands, a supermarket chain in the Gulf): they choose
    their roles like any other organisation, with country set to where they are registered. """
    business_type: BusinessType | Unset = UNSET
    """ Version 1's single business type, still accepted: it is added to stakeholder_roles (logistics as
    transport_3pl, finance as bank_lender, every other type as itself). The platform's business types and other. """
    operating_countries: list[str] | Unset = UNSET
    size_band: NetworkSizeBand | Unset = UNSET
    """ How many people work in the organisation: solo, 2_10, 11_50, 51_250, 251_1000, over_1000. """
    industries: list[NetworkIndustry] | Unset = UNSET
    export_source: NetworkExportSource | Unset = UNSET
    trade_lanes: list[str] | Unset = UNSET
    sources_from_kenyan_exporters: NetworkSourcesFromKenyanExporters | Unset = UNSET
    """ An overseas buyer's answer to "Do you buy from Kenyan exporters?" """
    sourcing_countries: list[str] | Unset = UNSET
    producers_sourced_band: NetworkMetricBand | Unset = UNSET
    """ A self-declared count in a band: 0_10, 11_50, 51_200, 201_1000, 1001_10000, over_10000, not_tracked,
    prefer_not_to_say. """
    sells: NetworkSells | Unset = UNSET
    jurisdiction_level: NetworkJurisdictionLevel | Unset = UNSET
    mandate_areas: list[NetworkMandateArea] | Unset = UNSET
    """ Regulators, government and trade bodies, auditors. """
    regulated_services: list[NetworkRegulatedService] | Unset = UNSET
    """ Banks, lenders and insurers. """
    channel_structure: list[NetworkChannel] | Unset = UNSET
    """ Manufacturers and producers. """
    maturity: NetworkMaturity | Unset = UNSET
    """ What the business runs on today (one choice): paper_whatsapp, excel, accounting_software, erp,
    erp_with_execution (an ERP with a WMS, TMS or OMS), own_platform, mixed. """
    system_types: list[NetworkSystemType] | Unset = UNSET
    integration_methods: list[NetworkIntegrationMethod] | Unset = UNSET
    """ How its systems can connect (unknown stands alone, 422 unknown_with_others). """
    it_support: NetworkITSupport | Unset = UNSET
    manual_gaps: list[NetworkManualGap] | Unset = UNSET
    """ What it wants to digitise first. """
    metrics: list[NetworkMetric] | Unset = UNSET
    """ Up to 6 self-declared measures (all optional), unique names. Never revenue, customer names or documents. """
    goals: list[NetworkGoal] | Unset = UNSET
    primary_goal: NetworkGoal | Unset = UNSET
    assistance_mode: NetworkAssistanceMode | Unset = UNSET
    timeline: NetworkTimeline | Unset = UNSET
    website: str | Unset = UNSET
    """ Optional: http(s) address. """
    city: str | Unset = UNSET
    areas_served: list[str] | Unset = UNSET
    """ Optional (required in version 1). The counties, regions or towns you serve, in Kenya or abroad, or a
    transporter's service area (plain text, 2 to 80 characters each, no duplicates). """
    monthly_orders_band: MonthlyOrdersBand | Unset = UNSET
    """ Version 1's estimate of the orders your business places or receives in a month, in bands (optional; version
    2 sends metrics). """
    trading_partners: list[str] | Unset = UNSET
    """ Optional: businesses you trade with today (plain text names, 2 to 200 characters each), so Tubebe can plan
    who joins together. Kept with your request and erased with it. """
    kenyan_suppliers: list[str] | Unset = UNSET
    """ Optional, while join_cross_border_enabled is on and sources_from_kenyan_exporters is yes or planning (else
    422 not_applicable; flag off: 422 unknown_field): the Kenyan exporters you buy from (plain text names, 2 to 200
    characters each, no duplicates). Tubebe checks whether one of them is on the network; staff ask a named exporter
    to confirm only when exporter_confirmation_opt_in is true. Never shown back; kept with your request and erased
    with it. Notice join-notice-2026-11-v5 or join-notice-2026-11-v6. """
    exporter_confirmation_opt_in: bool | Unset = False
    """ The separate box "You may ask the exporters I named to confirm they supply us", unticked by default and
    shown only with kenyan_suppliers. Only when true may Tubebe ask a Kenyan exporter you named that is on the
    network to confirm that it supplies your organisation, telling it only your organisation's name. true needs
    kenyan_suppliers (else 422 not_applicable) and consent_text_version join-notice-2026-11-v6 (else 422
    must_be_join-notice-2026-11-v6). Stored with the request and never changed. """
    vendors: str | Unset = UNSET
    """ Optional plain text, never required. The names of the systems you run (for example "SAP, Sage 300, Odoo").
    Kept with your request and erased with it. """
    contact_title: str | Unset = UNSET
    """ The contact's job title (required with stakeholder_roles). """
    contact_phone: str | Unset = UNSET
    """ Optional, E.164 in any country (+254..., +44...). Required when preferred_contact_channel is phone or
    whatsapp. """
    preferred_contact_channel: NetworkContactChannel | Unset = UNSET
    marketing_opt_in: bool | Unset = False
    """ Separate from consent and unticked by default: news about Tubebe. Not needed to join. """
    applicant_message: str | Unset = UNSET
    """ Optional plain text for the reviewer. """
    source: NetworkRequestCreateSource | Unset = UNSET
    """ Where the request was sent from (default other). """
    campaign: str | Unset = UNSET
    """ Optional campaign token (utm_campaign), never personal data. """
    turnstile_token: str | Unset = UNSET
    """ The Cloudflare Turnstile token, required when the environment has a challenge configured. """

    def to_dict(self) -> dict[str, Any]:
        legal_name = self.legal_name

        country = self.country

        contact_name = self.contact_name

        contact_email = self.contact_email

        consent = self.consent

        consent_text_version = self.consent_text_version

        stakeholder_roles: list[str] | Unset = UNSET
        if not isinstance(self.stakeholder_roles, Unset):
            stakeholder_roles = []
            for stakeholder_roles_item_data in self.stakeholder_roles:
                stakeholder_roles_item: str = stakeholder_roles_item_data
                stakeholder_roles.append(stakeholder_roles_item)

        primary_role: str | Unset = UNSET
        if not isinstance(self.primary_role, Unset):
            primary_role = self.primary_role

        business_type: str | Unset = UNSET
        if not isinstance(self.business_type, Unset):
            business_type = self.business_type

        operating_countries: list[str] | Unset = UNSET
        if not isinstance(self.operating_countries, Unset):
            operating_countries = self.operating_countries

        size_band: str | Unset = UNSET
        if not isinstance(self.size_band, Unset):
            size_band = self.size_band

        industries: list[str] | Unset = UNSET
        if not isinstance(self.industries, Unset):
            industries = []
            for industries_item_data in self.industries:
                industries_item: str = industries_item_data
                industries.append(industries_item)

        export_source: str | Unset = UNSET
        if not isinstance(self.export_source, Unset):
            export_source = self.export_source

        trade_lanes: list[str] | Unset = UNSET
        if not isinstance(self.trade_lanes, Unset):
            trade_lanes = self.trade_lanes

        sources_from_kenyan_exporters: str | Unset = UNSET
        if not isinstance(self.sources_from_kenyan_exporters, Unset):
            sources_from_kenyan_exporters = self.sources_from_kenyan_exporters

        sourcing_countries: list[str] | Unset = UNSET
        if not isinstance(self.sourcing_countries, Unset):
            sourcing_countries = self.sourcing_countries

        producers_sourced_band: str | Unset = UNSET
        if not isinstance(self.producers_sourced_band, Unset):
            producers_sourced_band = self.producers_sourced_band

        sells: str | Unset = UNSET
        if not isinstance(self.sells, Unset):
            sells = self.sells

        jurisdiction_level: str | Unset = UNSET
        if not isinstance(self.jurisdiction_level, Unset):
            jurisdiction_level = self.jurisdiction_level

        mandate_areas: list[str] | Unset = UNSET
        if not isinstance(self.mandate_areas, Unset):
            mandate_areas = []
            for mandate_areas_item_data in self.mandate_areas:
                mandate_areas_item: str = mandate_areas_item_data
                mandate_areas.append(mandate_areas_item)

        regulated_services: list[str] | Unset = UNSET
        if not isinstance(self.regulated_services, Unset):
            regulated_services = []
            for regulated_services_item_data in self.regulated_services:
                regulated_services_item: str = regulated_services_item_data
                regulated_services.append(regulated_services_item)

        channel_structure: list[str] | Unset = UNSET
        if not isinstance(self.channel_structure, Unset):
            channel_structure = []
            for channel_structure_item_data in self.channel_structure:
                channel_structure_item: str = channel_structure_item_data
                channel_structure.append(channel_structure_item)

        maturity: str | Unset = UNSET
        if not isinstance(self.maturity, Unset):
            maturity = self.maturity

        system_types: list[str] | Unset = UNSET
        if not isinstance(self.system_types, Unset):
            system_types = []
            for system_types_item_data in self.system_types:
                system_types_item: str = system_types_item_data
                system_types.append(system_types_item)

        integration_methods: list[str] | Unset = UNSET
        if not isinstance(self.integration_methods, Unset):
            integration_methods = []
            for integration_methods_item_data in self.integration_methods:
                integration_methods_item: str = integration_methods_item_data
                integration_methods.append(integration_methods_item)

        it_support: str | Unset = UNSET
        if not isinstance(self.it_support, Unset):
            it_support = self.it_support

        manual_gaps: list[str] | Unset = UNSET
        if not isinstance(self.manual_gaps, Unset):
            manual_gaps = []
            for manual_gaps_item_data in self.manual_gaps:
                manual_gaps_item: str = manual_gaps_item_data
                manual_gaps.append(manual_gaps_item)

        metrics: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.metrics, Unset):
            metrics = []
            for metrics_item_data in self.metrics:
                metrics_item = metrics_item_data.to_dict()
                metrics.append(metrics_item)

        goals: list[str] | Unset = UNSET
        if not isinstance(self.goals, Unset):
            goals = []
            for goals_item_data in self.goals:
                goals_item: str = goals_item_data
                goals.append(goals_item)

        primary_goal: str | Unset = UNSET
        if not isinstance(self.primary_goal, Unset):
            primary_goal = self.primary_goal

        assistance_mode: str | Unset = UNSET
        if not isinstance(self.assistance_mode, Unset):
            assistance_mode = self.assistance_mode

        timeline: str | Unset = UNSET
        if not isinstance(self.timeline, Unset):
            timeline = self.timeline

        website = self.website

        city = self.city

        areas_served: list[str] | Unset = UNSET
        if not isinstance(self.areas_served, Unset):
            areas_served = self.areas_served

        monthly_orders_band: str | Unset = UNSET
        if not isinstance(self.monthly_orders_band, Unset):
            monthly_orders_band = self.monthly_orders_band

        trading_partners: list[str] | Unset = UNSET
        if not isinstance(self.trading_partners, Unset):
            trading_partners = self.trading_partners

        kenyan_suppliers: list[str] | Unset = UNSET
        if not isinstance(self.kenyan_suppliers, Unset):
            kenyan_suppliers = self.kenyan_suppliers

        exporter_confirmation_opt_in = self.exporter_confirmation_opt_in

        vendors = self.vendors

        contact_title = self.contact_title

        contact_phone = self.contact_phone

        preferred_contact_channel: str | Unset = UNSET
        if not isinstance(self.preferred_contact_channel, Unset):
            preferred_contact_channel = self.preferred_contact_channel

        marketing_opt_in = self.marketing_opt_in

        applicant_message = self.applicant_message

        source: str | Unset = UNSET
        if not isinstance(self.source, Unset):
            source = self.source

        campaign = self.campaign

        turnstile_token = self.turnstile_token

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "legal_name": legal_name,
                "country": country,
                "contact_name": contact_name,
                "contact_email": contact_email,
                "consent": consent,
                "consent_text_version": consent_text_version,
            }
        )
        if stakeholder_roles is not UNSET:
            field_dict["stakeholder_roles"] = stakeholder_roles
        if primary_role is not UNSET:
            field_dict["primary_role"] = primary_role
        if business_type is not UNSET:
            field_dict["business_type"] = business_type
        if operating_countries is not UNSET:
            field_dict["operating_countries"] = operating_countries
        if size_band is not UNSET:
            field_dict["size_band"] = size_band
        if industries is not UNSET:
            field_dict["industries"] = industries
        if export_source is not UNSET:
            field_dict["export_source"] = export_source
        if trade_lanes is not UNSET:
            field_dict["trade_lanes"] = trade_lanes
        if sources_from_kenyan_exporters is not UNSET:
            field_dict["sources_from_kenyan_exporters"] = sources_from_kenyan_exporters
        if sourcing_countries is not UNSET:
            field_dict["sourcing_countries"] = sourcing_countries
        if producers_sourced_band is not UNSET:
            field_dict["producers_sourced_band"] = producers_sourced_band
        if sells is not UNSET:
            field_dict["sells"] = sells
        if jurisdiction_level is not UNSET:
            field_dict["jurisdiction_level"] = jurisdiction_level
        if mandate_areas is not UNSET:
            field_dict["mandate_areas"] = mandate_areas
        if regulated_services is not UNSET:
            field_dict["regulated_services"] = regulated_services
        if channel_structure is not UNSET:
            field_dict["channel_structure"] = channel_structure
        if maturity is not UNSET:
            field_dict["maturity"] = maturity
        if system_types is not UNSET:
            field_dict["system_types"] = system_types
        if integration_methods is not UNSET:
            field_dict["integration_methods"] = integration_methods
        if it_support is not UNSET:
            field_dict["it_support"] = it_support
        if manual_gaps is not UNSET:
            field_dict["manual_gaps"] = manual_gaps
        if metrics is not UNSET:
            field_dict["metrics"] = metrics
        if goals is not UNSET:
            field_dict["goals"] = goals
        if primary_goal is not UNSET:
            field_dict["primary_goal"] = primary_goal
        if assistance_mode is not UNSET:
            field_dict["assistance_mode"] = assistance_mode
        if timeline is not UNSET:
            field_dict["timeline"] = timeline
        if website is not UNSET:
            field_dict["website"] = website
        if city is not UNSET:
            field_dict["city"] = city
        if areas_served is not UNSET:
            field_dict["areas_served"] = areas_served
        if monthly_orders_band is not UNSET:
            field_dict["monthly_orders_band"] = monthly_orders_band
        if trading_partners is not UNSET:
            field_dict["trading_partners"] = trading_partners
        if kenyan_suppliers is not UNSET:
            field_dict["kenyan_suppliers"] = kenyan_suppliers
        if exporter_confirmation_opt_in is not UNSET:
            field_dict["exporter_confirmation_opt_in"] = exporter_confirmation_opt_in
        if vendors is not UNSET:
            field_dict["vendors"] = vendors
        if contact_title is not UNSET:
            field_dict["contact_title"] = contact_title
        if contact_phone is not UNSET:
            field_dict["contact_phone"] = contact_phone
        if preferred_contact_channel is not UNSET:
            field_dict["preferred_contact_channel"] = preferred_contact_channel
        if marketing_opt_in is not UNSET:
            field_dict["marketing_opt_in"] = marketing_opt_in
        if applicant_message is not UNSET:
            field_dict["applicant_message"] = applicant_message
        if source is not UNSET:
            field_dict["source"] = source
        if campaign is not UNSET:
            field_dict["campaign"] = campaign
        if turnstile_token is not UNSET:
            field_dict["turnstile_token"] = turnstile_token

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.network_metric import NetworkMetric

        d = dict(src_dict)
        legal_name = d.pop("legal_name")

        country = d.pop("country")

        contact_name = d.pop("contact_name")

        contact_email = d.pop("contact_email")

        consent = d.pop("consent")

        consent_text_version = d.pop("consent_text_version")

        _stakeholder_roles = d.pop("stakeholder_roles", UNSET)
        stakeholder_roles: list[NetworkStakeholderRole] | Unset = UNSET
        if _stakeholder_roles is not UNSET:
            stakeholder_roles = []
            for stakeholder_roles_item_data in _stakeholder_roles:
                stakeholder_roles_item = check_network_stakeholder_role(
                    stakeholder_roles_item_data
                )

                stakeholder_roles.append(stakeholder_roles_item)

        _primary_role = d.pop("primary_role", UNSET)
        primary_role: NetworkStakeholderRole | Unset
        if isinstance(_primary_role, Unset):
            primary_role = UNSET
        else:
            primary_role = check_network_stakeholder_role(_primary_role)

        _business_type = d.pop("business_type", UNSET)
        business_type: BusinessType | Unset
        if isinstance(_business_type, Unset):
            business_type = UNSET
        else:
            business_type = check_business_type(_business_type)

        operating_countries = cast(list[str], d.pop("operating_countries", UNSET))

        _size_band = d.pop("size_band", UNSET)
        size_band: NetworkSizeBand | Unset
        if isinstance(_size_band, Unset):
            size_band = UNSET
        else:
            size_band = check_network_size_band(_size_band)

        _industries = d.pop("industries", UNSET)
        industries: list[NetworkIndustry] | Unset = UNSET
        if _industries is not UNSET:
            industries = []
            for industries_item_data in _industries:
                industries_item = check_network_industry(industries_item_data)

                industries.append(industries_item)

        _export_source = d.pop("export_source", UNSET)
        export_source: NetworkExportSource | Unset
        if isinstance(_export_source, Unset):
            export_source = UNSET
        else:
            export_source = check_network_export_source(_export_source)

        trade_lanes = cast(list[str], d.pop("trade_lanes", UNSET))

        _sources_from_kenyan_exporters = d.pop("sources_from_kenyan_exporters", UNSET)
        sources_from_kenyan_exporters: NetworkSourcesFromKenyanExporters | Unset
        if isinstance(_sources_from_kenyan_exporters, Unset):
            sources_from_kenyan_exporters = UNSET
        else:
            sources_from_kenyan_exporters = check_network_sources_from_kenyan_exporters(
                _sources_from_kenyan_exporters
            )

        sourcing_countries = cast(list[str], d.pop("sourcing_countries", UNSET))

        _producers_sourced_band = d.pop("producers_sourced_band", UNSET)
        producers_sourced_band: NetworkMetricBand | Unset
        if isinstance(_producers_sourced_band, Unset):
            producers_sourced_band = UNSET
        else:
            producers_sourced_band = check_network_metric_band(_producers_sourced_band)

        _sells = d.pop("sells", UNSET)
        sells: NetworkSells | Unset
        if isinstance(_sells, Unset):
            sells = UNSET
        else:
            sells = check_network_sells(_sells)

        _jurisdiction_level = d.pop("jurisdiction_level", UNSET)
        jurisdiction_level: NetworkJurisdictionLevel | Unset
        if isinstance(_jurisdiction_level, Unset):
            jurisdiction_level = UNSET
        else:
            jurisdiction_level = check_network_jurisdiction_level(_jurisdiction_level)

        _mandate_areas = d.pop("mandate_areas", UNSET)
        mandate_areas: list[NetworkMandateArea] | Unset = UNSET
        if _mandate_areas is not UNSET:
            mandate_areas = []
            for mandate_areas_item_data in _mandate_areas:
                mandate_areas_item = check_network_mandate_area(mandate_areas_item_data)

                mandate_areas.append(mandate_areas_item)

        _regulated_services = d.pop("regulated_services", UNSET)
        regulated_services: list[NetworkRegulatedService] | Unset = UNSET
        if _regulated_services is not UNSET:
            regulated_services = []
            for regulated_services_item_data in _regulated_services:
                regulated_services_item = check_network_regulated_service(
                    regulated_services_item_data
                )

                regulated_services.append(regulated_services_item)

        _channel_structure = d.pop("channel_structure", UNSET)
        channel_structure: list[NetworkChannel] | Unset = UNSET
        if _channel_structure is not UNSET:
            channel_structure = []
            for channel_structure_item_data in _channel_structure:
                channel_structure_item = check_network_channel(
                    channel_structure_item_data
                )

                channel_structure.append(channel_structure_item)

        _maturity = d.pop("maturity", UNSET)
        maturity: NetworkMaturity | Unset
        if isinstance(_maturity, Unset):
            maturity = UNSET
        else:
            maturity = check_network_maturity(_maturity)

        _system_types = d.pop("system_types", UNSET)
        system_types: list[NetworkSystemType] | Unset = UNSET
        if _system_types is not UNSET:
            system_types = []
            for system_types_item_data in _system_types:
                system_types_item = check_network_system_type(system_types_item_data)

                system_types.append(system_types_item)

        _integration_methods = d.pop("integration_methods", UNSET)
        integration_methods: list[NetworkIntegrationMethod] | Unset = UNSET
        if _integration_methods is not UNSET:
            integration_methods = []
            for integration_methods_item_data in _integration_methods:
                integration_methods_item = check_network_integration_method(
                    integration_methods_item_data
                )

                integration_methods.append(integration_methods_item)

        _it_support = d.pop("it_support", UNSET)
        it_support: NetworkITSupport | Unset
        if isinstance(_it_support, Unset):
            it_support = UNSET
        else:
            it_support = check_network_it_support(_it_support)

        _manual_gaps = d.pop("manual_gaps", UNSET)
        manual_gaps: list[NetworkManualGap] | Unset = UNSET
        if _manual_gaps is not UNSET:
            manual_gaps = []
            for manual_gaps_item_data in _manual_gaps:
                manual_gaps_item = check_network_manual_gap(manual_gaps_item_data)

                manual_gaps.append(manual_gaps_item)

        _metrics = d.pop("metrics", UNSET)
        metrics: list[NetworkMetric] | Unset = UNSET
        if _metrics is not UNSET:
            metrics = []
            for metrics_item_data in _metrics:
                metrics_item = NetworkMetric.from_dict(metrics_item_data)

                metrics.append(metrics_item)

        _goals = d.pop("goals", UNSET)
        goals: list[NetworkGoal] | Unset = UNSET
        if _goals is not UNSET:
            goals = []
            for goals_item_data in _goals:
                goals_item = check_network_goal(goals_item_data)

                goals.append(goals_item)

        _primary_goal = d.pop("primary_goal", UNSET)
        primary_goal: NetworkGoal | Unset
        if isinstance(_primary_goal, Unset):
            primary_goal = UNSET
        else:
            primary_goal = check_network_goal(_primary_goal)

        _assistance_mode = d.pop("assistance_mode", UNSET)
        assistance_mode: NetworkAssistanceMode | Unset
        if isinstance(_assistance_mode, Unset):
            assistance_mode = UNSET
        else:
            assistance_mode = check_network_assistance_mode(_assistance_mode)

        _timeline = d.pop("timeline", UNSET)
        timeline: NetworkTimeline | Unset
        if isinstance(_timeline, Unset):
            timeline = UNSET
        else:
            timeline = check_network_timeline(_timeline)

        website = d.pop("website", UNSET)

        city = d.pop("city", UNSET)

        areas_served = cast(list[str], d.pop("areas_served", UNSET))

        _monthly_orders_band = d.pop("monthly_orders_band", UNSET)
        monthly_orders_band: MonthlyOrdersBand | Unset
        if isinstance(_monthly_orders_band, Unset):
            monthly_orders_band = UNSET
        else:
            monthly_orders_band = check_monthly_orders_band(_monthly_orders_band)

        trading_partners = cast(list[str], d.pop("trading_partners", UNSET))

        kenyan_suppliers = cast(list[str], d.pop("kenyan_suppliers", UNSET))

        exporter_confirmation_opt_in = d.pop("exporter_confirmation_opt_in", UNSET)

        vendors = d.pop("vendors", UNSET)

        contact_title = d.pop("contact_title", UNSET)

        contact_phone = d.pop("contact_phone", UNSET)

        _preferred_contact_channel = d.pop("preferred_contact_channel", UNSET)
        preferred_contact_channel: NetworkContactChannel | Unset
        if isinstance(_preferred_contact_channel, Unset):
            preferred_contact_channel = UNSET
        else:
            preferred_contact_channel = check_network_contact_channel(
                _preferred_contact_channel
            )

        marketing_opt_in = d.pop("marketing_opt_in", UNSET)

        applicant_message = d.pop("applicant_message", UNSET)

        _source = d.pop("source", UNSET)
        source: NetworkRequestCreateSource | Unset
        if isinstance(_source, Unset):
            source = UNSET
        else:
            source = check_network_request_create_source(_source)

        campaign = d.pop("campaign", UNSET)

        turnstile_token = d.pop("turnstile_token", UNSET)

        network_request_create = cls(
            legal_name=legal_name,
            country=country,
            contact_name=contact_name,
            contact_email=contact_email,
            consent=consent,
            consent_text_version=consent_text_version,
            stakeholder_roles=stakeholder_roles,
            primary_role=primary_role,
            business_type=business_type,
            operating_countries=operating_countries,
            size_band=size_band,
            industries=industries,
            export_source=export_source,
            trade_lanes=trade_lanes,
            sources_from_kenyan_exporters=sources_from_kenyan_exporters,
            sourcing_countries=sourcing_countries,
            producers_sourced_band=producers_sourced_band,
            sells=sells,
            jurisdiction_level=jurisdiction_level,
            mandate_areas=mandate_areas,
            regulated_services=regulated_services,
            channel_structure=channel_structure,
            maturity=maturity,
            system_types=system_types,
            integration_methods=integration_methods,
            it_support=it_support,
            manual_gaps=manual_gaps,
            metrics=metrics,
            goals=goals,
            primary_goal=primary_goal,
            assistance_mode=assistance_mode,
            timeline=timeline,
            website=website,
            city=city,
            areas_served=areas_served,
            monthly_orders_band=monthly_orders_band,
            trading_partners=trading_partners,
            kenyan_suppliers=kenyan_suppliers,
            exporter_confirmation_opt_in=exporter_confirmation_opt_in,
            vendors=vendors,
            contact_title=contact_title,
            contact_phone=contact_phone,
            preferred_contact_channel=preferred_contact_channel,
            marketing_opt_in=marketing_opt_in,
            applicant_message=applicant_message,
            source=source,
            campaign=campaign,
            turnstile_token=turnstile_token,
        )

        return network_request_create
