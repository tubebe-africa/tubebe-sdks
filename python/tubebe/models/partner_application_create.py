# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.industry import Industry, check_industry
from ..models.partner_application_create_commercial_interest_item import (
    PartnerApplicationCreateCommercialInterestItem,
    check_partner_application_create_commercial_interest_item,
)
from ..models.partner_application_create_listing_interest import (
    PartnerApplicationCreateListingInterest,
    check_partner_application_create_listing_interest,
)
from ..models.partner_application_create_onboarding_capacity_band import (
    PartnerApplicationCreateOnboardingCapacityBand,
    check_partner_application_create_onboarding_capacity_band,
)
from ..models.partner_application_create_preferred_channel import (
    PartnerApplicationCreatePreferredChannel,
    check_partner_application_create_preferred_channel,
)
from ..models.partner_application_create_size_band import (
    PartnerApplicationCreateSizeBand,
    check_partner_application_create_size_band,
)
from ..models.partner_application_create_source import (
    PartnerApplicationCreateSource,
    check_partner_application_create_source,
)
from ..models.partner_application_create_technical_readiness import (
    PartnerApplicationCreateTechnicalReadiness,
    check_partner_application_create_technical_readiness,
)
from ..models.partner_application_create_timeline import (
    PartnerApplicationCreateTimeline,
    check_partner_application_create_timeline,
)
from ..models.partner_application_create_tubebe_objects_item import (
    PartnerApplicationCreateTubebeObjectsItem,
    check_partner_application_create_tubebe_objects_item,
)
from ..models.partner_application_create_years_operating_band import (
    PartnerApplicationCreateYearsOperatingBand,
    check_partner_application_create_years_operating_band,
)
from ..models.partner_category import PartnerCategory, check_partner_category
from ..models.partner_customer_segment import (
    PartnerCustomerSegment,
    check_partner_customer_segment,
)
from ..models.partner_proposition import PartnerProposition, check_partner_proposition
from ..models.partner_role import PartnerRole, check_partner_role
from ..models.partner_track import PartnerTrack, check_partner_track
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.partner_capabilities_by_track import PartnerCapabilitiesByTrack
    from ..models.partner_proposed_offer import PartnerProposedOffer
    from ..models.partner_security_self_assessment import PartnerSecuritySelfAssessment


T = TypeVar("T", bound="PartnerApplicationCreate")


@_attrs_define
class PartnerApplicationCreate:
    """ "Become a partner". Version 1 (the minimal body: legal name, country, contact, roles_requested, consent) stays valid
    as it was. A body that carries any other field below is a version 2 application, which must also name tracks,
    primary_track, partner_categories (or roles_requested, mapped one to one onto categories), declaration_accurate true
    and consent_text_version partners-applicant-notice@5 (or @3, from a form shown before @5). Every field is checked on
    the server (any other notice: 422 must_be_partners-applicant-notice@5); free text is plain text; there are no
    uploads, keys, passwords or reports. Submitting grants nothing: no account, credential, partner status,
    certification, listing or right to transact.

    """

    legal_name: str
    country: str
    contact_name: str
    contact_email: str
    consent: bool
    """ Consent to the privacy notice named by consent_text_version. """
    consent_text_version: str
    """ Version 2 applications: partners-applicant-notice@5 (the current notice), or @3. """
    roles_requested: list[PartnerRole] | Unset = UNSET
    """ Version 1: required. Version 2: optional, mapped onto partner_categories. """
    website: str | Unset = UNSET
    """ An https URL with a DNS host name (no IP literal, no internationalised or punycode label, no user
    information, no port). """
    applicant_message: str | Unset = UNSET
    """ Optional notes. Plain text. """
    source: PartnerApplicationCreateSource | Unset = UNSET
    """ A version 1 application from the developer portal is refused (422 developer_portal_v1_retired on source):
    the portal's anonymous form is retired, and signed-in people apply through the partner journey. """
    turnstile_token: str | Unset = UNSET
    """ The Cloudflare Turnstile token, required when the environment has a challenge configured (none yet). """
    trading_name: str | Unset = UNSET
    tracks: list[PartnerTrack] | Unset = UNSET
    primary_track: PartnerTrack | Unset = UNSET
    """ A partner path: build (ISV and API), integrate (systems integrators), supply_technology (software and
    hardware), power_transactions (payments, finance, insurance), grow_network (channel, referral, implementation).
    """
    partner_categories: list[PartnerCategory] | Unset = UNSET
    primary_category: PartnerCategory | Unset = UNSET
    """ What the organisation is. The first six are the earlier partner roles (roles_requested). """
    operating_countries: list[str] | Unset = UNSET
    size_band: PartnerApplicationCreateSizeBand | Unset = UNSET
    """ People in the organisation. """
    years_operating_band: PartnerApplicationCreateYearsOperatingBand | Unset = UNSET
    description: str | Unset = UNSET
    """ What the organisation does. Plain text. """
    target_industries: list[Industry] | Unset = UNSET
    target_countries: list[str] | Unset = UNSET
    contact_title: str | Unset = UNSET
    """ The contact's work role. """
    contact_phone: str | Unset = UNSET
    """ Optional; E.164. Required when preferred_channel is phone or whatsapp. """
    preferred_channel: PartnerApplicationCreatePreferredChannel | Unset = UNSET
    marketing_opt_in: bool | Unset = False
    """ Separate from consent; optional; never required to apply. """
    capabilities_by_track: PartnerCapabilitiesByTrack | Unset = UNSET
    """ One section per partner type of the framework's table. A section is accepted only when a matching track or
    category was chosen (software: build, isv, developer; hardware: supply_technology, hardware; integration:
    integrate, integrator, msp, consultant; payments: power_transactions, payment_provider, fintech;
    finance_insurance: power_transactions, bank_lender, insurer; logistics_technology: supply_technology,
    logistics_technology; channel: grow_network, channel_distribution); otherwise 422 not_selected. Never licence
    documents, customer-level data or secrets: those belong to secure diligence after review. """
    proposition: list[PartnerProposition] | Unset = UNSET
    customer_segments: list[PartnerCustomerSegment] | Unset = UNSET
    tubebe_objects: list[PartnerApplicationCreateTubebeObjectsItem] | Unset = UNSET
    onboarding_capacity_band: PartnerApplicationCreateOnboardingCapacityBand | Unset = (
        UNSET
    )
    """ Customers the partner can onboard per quarter. """
    timeline: PartnerApplicationCreateTimeline | Unset = UNSET
    """ The go-live timeframe. """
    listing_interest: PartnerApplicationCreateListingInterest | Unset = UNSET
    """ Interest in a later Partner Directory listing only; a listing is its own reviewed process. """
    proposed_offer: PartnerProposedOffer | Unset = UNSET
    """ Only when listing_interest is yes (otherwise 422). Interest only; nothing is listed. """
    technical_readiness: PartnerApplicationCreateTechnicalReadiness | Unset = UNSET
    security_self_assessment: PartnerSecuritySelfAssessment | Unset = UNSET
    """ Self-declared. Never passwords, production keys or penetration-test reports. """
    commercial_interest: (
        list[PartnerApplicationCreateCommercialInterestItem] | Unset
    ) = UNSET
    declaration_accurate: bool | Unset = UNSET
    """ Version 2: required. The applicant declares the information accurate. """

    def to_dict(self) -> dict[str, Any]:
        legal_name = self.legal_name

        country = self.country

        contact_name = self.contact_name

        contact_email = self.contact_email

        consent = self.consent

        consent_text_version = self.consent_text_version

        roles_requested: list[str] | Unset = UNSET
        if not isinstance(self.roles_requested, Unset):
            roles_requested = []
            for roles_requested_item_data in self.roles_requested:
                roles_requested_item: str = roles_requested_item_data
                roles_requested.append(roles_requested_item)

        website = self.website

        applicant_message = self.applicant_message

        source: str | Unset = UNSET
        if not isinstance(self.source, Unset):
            source = self.source

        turnstile_token = self.turnstile_token

        trading_name = self.trading_name

        tracks: list[str] | Unset = UNSET
        if not isinstance(self.tracks, Unset):
            tracks = []
            for tracks_item_data in self.tracks:
                tracks_item: str = tracks_item_data
                tracks.append(tracks_item)

        primary_track: str | Unset = UNSET
        if not isinstance(self.primary_track, Unset):
            primary_track = self.primary_track

        partner_categories: list[str] | Unset = UNSET
        if not isinstance(self.partner_categories, Unset):
            partner_categories = []
            for partner_categories_item_data in self.partner_categories:
                partner_categories_item: str = partner_categories_item_data
                partner_categories.append(partner_categories_item)

        primary_category: str | Unset = UNSET
        if not isinstance(self.primary_category, Unset):
            primary_category = self.primary_category

        operating_countries: list[str] | Unset = UNSET
        if not isinstance(self.operating_countries, Unset):
            operating_countries = self.operating_countries

        size_band: str | Unset = UNSET
        if not isinstance(self.size_band, Unset):
            size_band = self.size_band

        years_operating_band: str | Unset = UNSET
        if not isinstance(self.years_operating_band, Unset):
            years_operating_band = self.years_operating_band

        description = self.description

        target_industries: list[str] | Unset = UNSET
        if not isinstance(self.target_industries, Unset):
            target_industries = []
            for target_industries_item_data in self.target_industries:
                target_industries_item: str = target_industries_item_data
                target_industries.append(target_industries_item)

        target_countries: list[str] | Unset = UNSET
        if not isinstance(self.target_countries, Unset):
            target_countries = self.target_countries

        contact_title = self.contact_title

        contact_phone = self.contact_phone

        preferred_channel: str | Unset = UNSET
        if not isinstance(self.preferred_channel, Unset):
            preferred_channel = self.preferred_channel

        marketing_opt_in = self.marketing_opt_in

        capabilities_by_track: dict[str, Any] | Unset = UNSET
        if not isinstance(self.capabilities_by_track, Unset):
            capabilities_by_track = self.capabilities_by_track.to_dict()

        proposition: list[str] | Unset = UNSET
        if not isinstance(self.proposition, Unset):
            proposition = []
            for proposition_item_data in self.proposition:
                proposition_item: str = proposition_item_data
                proposition.append(proposition_item)

        customer_segments: list[str] | Unset = UNSET
        if not isinstance(self.customer_segments, Unset):
            customer_segments = []
            for customer_segments_item_data in self.customer_segments:
                customer_segments_item: str = customer_segments_item_data
                customer_segments.append(customer_segments_item)

        tubebe_objects: list[str] | Unset = UNSET
        if not isinstance(self.tubebe_objects, Unset):
            tubebe_objects = []
            for tubebe_objects_item_data in self.tubebe_objects:
                tubebe_objects_item: str = tubebe_objects_item_data
                tubebe_objects.append(tubebe_objects_item)

        onboarding_capacity_band: str | Unset = UNSET
        if not isinstance(self.onboarding_capacity_band, Unset):
            onboarding_capacity_band = self.onboarding_capacity_band

        timeline: str | Unset = UNSET
        if not isinstance(self.timeline, Unset):
            timeline = self.timeline

        listing_interest: str | Unset = UNSET
        if not isinstance(self.listing_interest, Unset):
            listing_interest = self.listing_interest

        proposed_offer: dict[str, Any] | Unset = UNSET
        if not isinstance(self.proposed_offer, Unset):
            proposed_offer = self.proposed_offer.to_dict()

        technical_readiness: str | Unset = UNSET
        if not isinstance(self.technical_readiness, Unset):
            technical_readiness = self.technical_readiness

        security_self_assessment: dict[str, Any] | Unset = UNSET
        if not isinstance(self.security_self_assessment, Unset):
            security_self_assessment = self.security_self_assessment.to_dict()

        commercial_interest: list[str] | Unset = UNSET
        if not isinstance(self.commercial_interest, Unset):
            commercial_interest = []
            for commercial_interest_item_data in self.commercial_interest:
                commercial_interest_item: str = commercial_interest_item_data
                commercial_interest.append(commercial_interest_item)

        declaration_accurate = self.declaration_accurate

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
        if roles_requested is not UNSET:
            field_dict["roles_requested"] = roles_requested
        if website is not UNSET:
            field_dict["website"] = website
        if applicant_message is not UNSET:
            field_dict["applicant_message"] = applicant_message
        if source is not UNSET:
            field_dict["source"] = source
        if turnstile_token is not UNSET:
            field_dict["turnstile_token"] = turnstile_token
        if trading_name is not UNSET:
            field_dict["trading_name"] = trading_name
        if tracks is not UNSET:
            field_dict["tracks"] = tracks
        if primary_track is not UNSET:
            field_dict["primary_track"] = primary_track
        if partner_categories is not UNSET:
            field_dict["partner_categories"] = partner_categories
        if primary_category is not UNSET:
            field_dict["primary_category"] = primary_category
        if operating_countries is not UNSET:
            field_dict["operating_countries"] = operating_countries
        if size_band is not UNSET:
            field_dict["size_band"] = size_band
        if years_operating_band is not UNSET:
            field_dict["years_operating_band"] = years_operating_band
        if description is not UNSET:
            field_dict["description"] = description
        if target_industries is not UNSET:
            field_dict["target_industries"] = target_industries
        if target_countries is not UNSET:
            field_dict["target_countries"] = target_countries
        if contact_title is not UNSET:
            field_dict["contact_title"] = contact_title
        if contact_phone is not UNSET:
            field_dict["contact_phone"] = contact_phone
        if preferred_channel is not UNSET:
            field_dict["preferred_channel"] = preferred_channel
        if marketing_opt_in is not UNSET:
            field_dict["marketing_opt_in"] = marketing_opt_in
        if capabilities_by_track is not UNSET:
            field_dict["capabilities_by_track"] = capabilities_by_track
        if proposition is not UNSET:
            field_dict["proposition"] = proposition
        if customer_segments is not UNSET:
            field_dict["customer_segments"] = customer_segments
        if tubebe_objects is not UNSET:
            field_dict["tubebe_objects"] = tubebe_objects
        if onboarding_capacity_band is not UNSET:
            field_dict["onboarding_capacity_band"] = onboarding_capacity_band
        if timeline is not UNSET:
            field_dict["timeline"] = timeline
        if listing_interest is not UNSET:
            field_dict["listing_interest"] = listing_interest
        if proposed_offer is not UNSET:
            field_dict["proposed_offer"] = proposed_offer
        if technical_readiness is not UNSET:
            field_dict["technical_readiness"] = technical_readiness
        if security_self_assessment is not UNSET:
            field_dict["security_self_assessment"] = security_self_assessment
        if commercial_interest is not UNSET:
            field_dict["commercial_interest"] = commercial_interest
        if declaration_accurate is not UNSET:
            field_dict["declaration_accurate"] = declaration_accurate

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.partner_capabilities_by_track import (
            PartnerCapabilitiesByTrack,
        )
        from ..models.partner_proposed_offer import (
            PartnerProposedOffer,
        )
        from ..models.partner_security_self_assessment import (
            PartnerSecuritySelfAssessment,
        )

        d = dict(src_dict)
        legal_name = d.pop("legal_name")

        country = d.pop("country")

        contact_name = d.pop("contact_name")

        contact_email = d.pop("contact_email")

        consent = d.pop("consent")

        consent_text_version = d.pop("consent_text_version")

        _roles_requested = d.pop("roles_requested", UNSET)
        roles_requested: list[PartnerRole] | Unset = UNSET
        if _roles_requested is not UNSET:
            roles_requested = []
            for roles_requested_item_data in _roles_requested:
                roles_requested_item = check_partner_role(roles_requested_item_data)

                roles_requested.append(roles_requested_item)

        website = d.pop("website", UNSET)

        applicant_message = d.pop("applicant_message", UNSET)

        _source = d.pop("source", UNSET)
        source: PartnerApplicationCreateSource | Unset
        if isinstance(_source, Unset):
            source = UNSET
        else:
            source = check_partner_application_create_source(_source)

        turnstile_token = d.pop("turnstile_token", UNSET)

        trading_name = d.pop("trading_name", UNSET)

        _tracks = d.pop("tracks", UNSET)
        tracks: list[PartnerTrack] | Unset = UNSET
        if _tracks is not UNSET:
            tracks = []
            for tracks_item_data in _tracks:
                tracks_item = check_partner_track(tracks_item_data)

                tracks.append(tracks_item)

        _primary_track = d.pop("primary_track", UNSET)
        primary_track: PartnerTrack | Unset
        if isinstance(_primary_track, Unset):
            primary_track = UNSET
        else:
            primary_track = check_partner_track(_primary_track)

        _partner_categories = d.pop("partner_categories", UNSET)
        partner_categories: list[PartnerCategory] | Unset = UNSET
        if _partner_categories is not UNSET:
            partner_categories = []
            for partner_categories_item_data in _partner_categories:
                partner_categories_item = check_partner_category(
                    partner_categories_item_data
                )

                partner_categories.append(partner_categories_item)

        _primary_category = d.pop("primary_category", UNSET)
        primary_category: PartnerCategory | Unset
        if isinstance(_primary_category, Unset):
            primary_category = UNSET
        else:
            primary_category = check_partner_category(_primary_category)

        operating_countries = cast(list[str], d.pop("operating_countries", UNSET))

        _size_band = d.pop("size_band", UNSET)
        size_band: PartnerApplicationCreateSizeBand | Unset
        if isinstance(_size_band, Unset):
            size_band = UNSET
        else:
            size_band = check_partner_application_create_size_band(_size_band)

        _years_operating_band = d.pop("years_operating_band", UNSET)
        years_operating_band: PartnerApplicationCreateYearsOperatingBand | Unset
        if isinstance(_years_operating_band, Unset):
            years_operating_band = UNSET
        else:
            years_operating_band = (
                check_partner_application_create_years_operating_band(
                    _years_operating_band
                )
            )

        description = d.pop("description", UNSET)

        _target_industries = d.pop("target_industries", UNSET)
        target_industries: list[Industry] | Unset = UNSET
        if _target_industries is not UNSET:
            target_industries = []
            for target_industries_item_data in _target_industries:
                target_industries_item = check_industry(target_industries_item_data)

                target_industries.append(target_industries_item)

        target_countries = cast(list[str], d.pop("target_countries", UNSET))

        contact_title = d.pop("contact_title", UNSET)

        contact_phone = d.pop("contact_phone", UNSET)

        _preferred_channel = d.pop("preferred_channel", UNSET)
        preferred_channel: PartnerApplicationCreatePreferredChannel | Unset
        if isinstance(_preferred_channel, Unset):
            preferred_channel = UNSET
        else:
            preferred_channel = check_partner_application_create_preferred_channel(
                _preferred_channel
            )

        marketing_opt_in = d.pop("marketing_opt_in", UNSET)

        _capabilities_by_track = d.pop("capabilities_by_track", UNSET)
        capabilities_by_track: PartnerCapabilitiesByTrack | Unset
        if isinstance(_capabilities_by_track, Unset):
            capabilities_by_track = UNSET
        else:
            capabilities_by_track = PartnerCapabilitiesByTrack.from_dict(
                _capabilities_by_track
            )

        _proposition = d.pop("proposition", UNSET)
        proposition: list[PartnerProposition] | Unset = UNSET
        if _proposition is not UNSET:
            proposition = []
            for proposition_item_data in _proposition:
                proposition_item = check_partner_proposition(proposition_item_data)

                proposition.append(proposition_item)

        _customer_segments = d.pop("customer_segments", UNSET)
        customer_segments: list[PartnerCustomerSegment] | Unset = UNSET
        if _customer_segments is not UNSET:
            customer_segments = []
            for customer_segments_item_data in _customer_segments:
                customer_segments_item = check_partner_customer_segment(
                    customer_segments_item_data
                )

                customer_segments.append(customer_segments_item)

        _tubebe_objects = d.pop("tubebe_objects", UNSET)
        tubebe_objects: list[PartnerApplicationCreateTubebeObjectsItem] | Unset = UNSET
        if _tubebe_objects is not UNSET:
            tubebe_objects = []
            for tubebe_objects_item_data in _tubebe_objects:
                tubebe_objects_item = (
                    check_partner_application_create_tubebe_objects_item(
                        tubebe_objects_item_data
                    )
                )

                tubebe_objects.append(tubebe_objects_item)

        _onboarding_capacity_band = d.pop("onboarding_capacity_band", UNSET)
        onboarding_capacity_band: PartnerApplicationCreateOnboardingCapacityBand | Unset
        if isinstance(_onboarding_capacity_band, Unset):
            onboarding_capacity_band = UNSET
        else:
            onboarding_capacity_band = (
                check_partner_application_create_onboarding_capacity_band(
                    _onboarding_capacity_band
                )
            )

        _timeline = d.pop("timeline", UNSET)
        timeline: PartnerApplicationCreateTimeline | Unset
        if isinstance(_timeline, Unset):
            timeline = UNSET
        else:
            timeline = check_partner_application_create_timeline(_timeline)

        _listing_interest = d.pop("listing_interest", UNSET)
        listing_interest: PartnerApplicationCreateListingInterest | Unset
        if isinstance(_listing_interest, Unset):
            listing_interest = UNSET
        else:
            listing_interest = check_partner_application_create_listing_interest(
                _listing_interest
            )

        _proposed_offer = d.pop("proposed_offer", UNSET)
        proposed_offer: PartnerProposedOffer | Unset
        if isinstance(_proposed_offer, Unset):
            proposed_offer = UNSET
        else:
            proposed_offer = PartnerProposedOffer.from_dict(_proposed_offer)

        _technical_readiness = d.pop("technical_readiness", UNSET)
        technical_readiness: PartnerApplicationCreateTechnicalReadiness | Unset
        if isinstance(_technical_readiness, Unset):
            technical_readiness = UNSET
        else:
            technical_readiness = check_partner_application_create_technical_readiness(
                _technical_readiness
            )

        _security_self_assessment = d.pop("security_self_assessment", UNSET)
        security_self_assessment: PartnerSecuritySelfAssessment | Unset
        if isinstance(_security_self_assessment, Unset):
            security_self_assessment = UNSET
        else:
            security_self_assessment = PartnerSecuritySelfAssessment.from_dict(
                _security_self_assessment
            )

        _commercial_interest = d.pop("commercial_interest", UNSET)
        commercial_interest: (
            list[PartnerApplicationCreateCommercialInterestItem] | Unset
        ) = UNSET
        if _commercial_interest is not UNSET:
            commercial_interest = []
            for commercial_interest_item_data in _commercial_interest:
                commercial_interest_item = (
                    check_partner_application_create_commercial_interest_item(
                        commercial_interest_item_data
                    )
                )

                commercial_interest.append(commercial_interest_item)

        declaration_accurate = d.pop("declaration_accurate", UNSET)

        partner_application_create = cls(
            legal_name=legal_name,
            country=country,
            contact_name=contact_name,
            contact_email=contact_email,
            consent=consent,
            consent_text_version=consent_text_version,
            roles_requested=roles_requested,
            website=website,
            applicant_message=applicant_message,
            source=source,
            turnstile_token=turnstile_token,
            trading_name=trading_name,
            tracks=tracks,
            primary_track=primary_track,
            partner_categories=partner_categories,
            primary_category=primary_category,
            operating_countries=operating_countries,
            size_band=size_band,
            years_operating_band=years_operating_band,
            description=description,
            target_industries=target_industries,
            target_countries=target_countries,
            contact_title=contact_title,
            contact_phone=contact_phone,
            preferred_channel=preferred_channel,
            marketing_opt_in=marketing_opt_in,
            capabilities_by_track=capabilities_by_track,
            proposition=proposition,
            customer_segments=customer_segments,
            tubebe_objects=tubebe_objects,
            onboarding_capacity_band=onboarding_capacity_band,
            timeline=timeline,
            listing_interest=listing_interest,
            proposed_offer=proposed_offer,
            technical_readiness=technical_readiness,
            security_self_assessment=security_self_assessment,
            commercial_interest=commercial_interest,
            declaration_accurate=declaration_accurate,
        )

        return partner_application_create
