# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.data_category import DataCategory, check_data_category
from ..models.industry import Industry, check_industry
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.compatibility import Compatibility
    from ..models.listing_content_hosting import ListingContentHosting
    from ..models.listing_content_pricing import ListingContentPricing


T = TypeVar("T", bound="ListingContent")


@_attrs_define
class ListingContent:
    """The reviewable content of a revision. Optional while a draft; submitting needs slug, name, summary, description,
    countries_served, industries, pricing and support_url. Immutable from submit (content_digest).

    """

    slug: str | Unset = UNSET
    """ Reviewed with the content; names that pass for Tubebe, a regulator or a payment network are refused (422
    unavailable). """
    name: str | Unset = UNSET
    summary: str | Unset = UNSET
    description: str | Unset = UNSET
    """ Plain text; never rendered as HTML. """
    solution_id: str | Unset = UNSET
    countries_served: list[str] | Unset = UNSET
    industries: list[Industry] | Unset = UNSET
    compatibility: list[Compatibility] | Unset = UNSET
    api_scopes_declared: list[str] | Unset = UNSET
    """ The API scopes the solution uses (scopes of this contract). """
    data_categories_declared: list[DataCategory] | Unset = UNSET
    hosting: ListingContentHosting | Unset = UNSET
    pricing: ListingContentPricing | Unset = UNSET
    support_url: str | Unset = UNSET
    """ An https URL with a DNS host name (no IP literal, no internationalised or punycode label, no user
    information, no port). """
    version_digest: str | Unset = UNSET
    """ The release digest you declare; not public at present. """

    def to_dict(self) -> dict[str, Any]:
        slug = self.slug

        name = self.name

        summary = self.summary

        description = self.description

        solution_id = self.solution_id

        countries_served: list[str] | Unset = UNSET
        if not isinstance(self.countries_served, Unset):
            countries_served = self.countries_served

        industries: list[str] | Unset = UNSET
        if not isinstance(self.industries, Unset):
            industries = []
            for industries_item_data in self.industries:
                industries_item: str = industries_item_data
                industries.append(industries_item)

        compatibility: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.compatibility, Unset):
            compatibility = []
            for compatibility_item_data in self.compatibility:
                compatibility_item = compatibility_item_data.to_dict()
                compatibility.append(compatibility_item)

        api_scopes_declared: list[str] | Unset = UNSET
        if not isinstance(self.api_scopes_declared, Unset):
            api_scopes_declared = self.api_scopes_declared

        data_categories_declared: list[str] | Unset = UNSET
        if not isinstance(self.data_categories_declared, Unset):
            data_categories_declared = []
            for data_categories_declared_item_data in self.data_categories_declared:
                data_categories_declared_item: str = data_categories_declared_item_data
                data_categories_declared.append(data_categories_declared_item)

        hosting: dict[str, Any] | Unset = UNSET
        if not isinstance(self.hosting, Unset):
            hosting = self.hosting.to_dict()

        pricing: dict[str, Any] | Unset = UNSET
        if not isinstance(self.pricing, Unset):
            pricing = self.pricing.to_dict()

        support_url = self.support_url

        version_digest = self.version_digest

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if slug is not UNSET:
            field_dict["slug"] = slug
        if name is not UNSET:
            field_dict["name"] = name
        if summary is not UNSET:
            field_dict["summary"] = summary
        if description is not UNSET:
            field_dict["description"] = description
        if solution_id is not UNSET:
            field_dict["solution_id"] = solution_id
        if countries_served is not UNSET:
            field_dict["countries_served"] = countries_served
        if industries is not UNSET:
            field_dict["industries"] = industries
        if compatibility is not UNSET:
            field_dict["compatibility"] = compatibility
        if api_scopes_declared is not UNSET:
            field_dict["api_scopes_declared"] = api_scopes_declared
        if data_categories_declared is not UNSET:
            field_dict["data_categories_declared"] = data_categories_declared
        if hosting is not UNSET:
            field_dict["hosting"] = hosting
        if pricing is not UNSET:
            field_dict["pricing"] = pricing
        if support_url is not UNSET:
            field_dict["support_url"] = support_url
        if version_digest is not UNSET:
            field_dict["version_digest"] = version_digest

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.compatibility import Compatibility
        from ..models.listing_content_hosting import (
            ListingContentHosting,
        )
        from ..models.listing_content_pricing import (
            ListingContentPricing,
        )

        d = dict(src_dict)
        slug = d.pop("slug", UNSET)

        name = d.pop("name", UNSET)

        summary = d.pop("summary", UNSET)

        description = d.pop("description", UNSET)

        solution_id = d.pop("solution_id", UNSET)

        countries_served = cast(list[str], d.pop("countries_served", UNSET))

        _industries = d.pop("industries", UNSET)
        industries: list[Industry] | Unset = UNSET
        if _industries is not UNSET:
            industries = []
            for industries_item_data in _industries:
                industries_item = check_industry(industries_item_data)

                industries.append(industries_item)

        _compatibility = d.pop("compatibility", UNSET)
        compatibility: list[Compatibility] | Unset = UNSET
        if _compatibility is not UNSET:
            compatibility = []
            for compatibility_item_data in _compatibility:
                compatibility_item = Compatibility.from_dict(compatibility_item_data)

                compatibility.append(compatibility_item)

        api_scopes_declared = cast(list[str], d.pop("api_scopes_declared", UNSET))

        _data_categories_declared = d.pop("data_categories_declared", UNSET)
        data_categories_declared: list[DataCategory] | Unset = UNSET
        if _data_categories_declared is not UNSET:
            data_categories_declared = []
            for data_categories_declared_item_data in _data_categories_declared:
                data_categories_declared_item = check_data_category(
                    data_categories_declared_item_data
                )

                data_categories_declared.append(data_categories_declared_item)

        _hosting = d.pop("hosting", UNSET)
        hosting: ListingContentHosting | Unset
        if isinstance(_hosting, Unset):
            hosting = UNSET
        else:
            hosting = ListingContentHosting.from_dict(_hosting)

        _pricing = d.pop("pricing", UNSET)
        pricing: ListingContentPricing | Unset
        if isinstance(_pricing, Unset):
            pricing = UNSET
        else:
            pricing = ListingContentPricing.from_dict(_pricing)

        support_url = d.pop("support_url", UNSET)

        version_digest = d.pop("version_digest", UNSET)

        listing_content = cls(
            slug=slug,
            name=name,
            summary=summary,
            description=description,
            solution_id=solution_id,
            countries_served=countries_served,
            industries=industries,
            compatibility=compatibility,
            api_scopes_declared=api_scopes_declared,
            data_categories_declared=data_categories_declared,
            hosting=hosting,
            pricing=pricing,
            support_url=support_url,
            version_digest=version_digest,
        )

        return listing_content
