# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import (
    TYPE_CHECKING,
    Any,
    Literal,
    TypeVar,
    cast,
)

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.data_category import DataCategory, check_data_category
from ..models.directory_listing_listing_basis import (
    DirectoryListingListingBasis,
    check_directory_listing_listing_basis,
)
from ..models.industry import Industry, check_industry
from ..models.listing_type import ListingType, check_listing_type

if TYPE_CHECKING:
    from ..models.directory_compatibility import DirectoryCompatibility
    from ..models.directory_listing_certification import DirectoryListingCertification
    from ..models.directory_listing_hosting import DirectoryListingHosting
    from ..models.directory_listing_marks import DirectoryListingMarks
    from ..models.directory_listing_pricing import DirectoryListingPricing
    from ..models.directory_listing_publisher import DirectoryListingPublisher
    from ..models.directory_listing_support import DirectoryListingSupport


T = TypeVar("T", bound="DirectoryListing")


@_attrs_define
class DirectoryListing:
    """The public projection: exactly these fields (an allowlist), built field by field. The publisher's legal name comes
    from the onboarded organisation, never from the listing. A listing is shown only while the publication eligibility
    predicate holds (migration 0191: KYB, an active profile, the publisher's authority, a valid certificate of the exact
    revision, editorial approval, nothing suspended, and for a regulated offering its licence check), so listing_basis
    is certified_integration (DS-323). marks carries the two existing marks only (DS-327).

    """

    object_: Literal["directory_listing"]
    id: str
    slug: str
    type_: ListingType
    """ The kind of listing. Which types an organisation may create follows its partner roles. """
    name: str
    summary: str
    description: str
    publisher: DirectoryListingPublisher
    countries_served: list[str]
    industries: list[Industry]
    compatibility: list[DirectoryCompatibility]
    api_scopes_declared: list[str]
    data_categories_declared: list[DataCategory]
    hosting: DirectoryListingHosting
    pricing: DirectoryListingPricing
    support: DirectoryListingSupport
    listing_basis: DirectoryListingListingBasis
    """ certified_integration: shown on a valid certificate of the exact revision (DS-323). Clients tolerate new
    values. """
    published_at: datetime.datetime
    certification: DirectoryListingCertification
    marks: DirectoryListingMarks
    """ The two existing marks only (DS-327, Brand Bible section 51): computed, never stored or partner-typed. """

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_

        id = self.id

        slug = self.slug

        type_: str = self.type_

        name = self.name

        summary = self.summary

        description = self.description

        publisher = self.publisher.to_dict()

        countries_served = self.countries_served

        industries = []
        for industries_item_data in self.industries:
            industries_item: str = industries_item_data
            industries.append(industries_item)

        compatibility = []
        for compatibility_item_data in self.compatibility:
            compatibility_item = compatibility_item_data.to_dict()
            compatibility.append(compatibility_item)

        api_scopes_declared = self.api_scopes_declared

        data_categories_declared = []
        for data_categories_declared_item_data in self.data_categories_declared:
            data_categories_declared_item: str = data_categories_declared_item_data
            data_categories_declared.append(data_categories_declared_item)

        hosting = self.hosting.to_dict()

        pricing = self.pricing.to_dict()

        support = self.support.to_dict()

        listing_basis: str = self.listing_basis

        published_at = self.published_at.isoformat()

        certification = self.certification.to_dict()

        marks = self.marks.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "object": object_,
                "id": id,
                "slug": slug,
                "type": type_,
                "name": name,
                "summary": summary,
                "description": description,
                "publisher": publisher,
                "countries_served": countries_served,
                "industries": industries,
                "compatibility": compatibility,
                "api_scopes_declared": api_scopes_declared,
                "data_categories_declared": data_categories_declared,
                "hosting": hosting,
                "pricing": pricing,
                "support": support,
                "listing_basis": listing_basis,
                "published_at": published_at,
                "certification": certification,
                "marks": marks,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.directory_compatibility import (
            DirectoryCompatibility,
        )
        from ..models.directory_listing_certification import (
            DirectoryListingCertification,
        )
        from ..models.directory_listing_hosting import (
            DirectoryListingHosting,
        )
        from ..models.directory_listing_marks import (
            DirectoryListingMarks,
        )
        from ..models.directory_listing_pricing import (
            DirectoryListingPricing,
        )
        from ..models.directory_listing_publisher import (
            DirectoryListingPublisher,
        )
        from ..models.directory_listing_support import (
            DirectoryListingSupport,
        )

        d = dict(src_dict)
        object_ = cast(Literal["directory_listing"], d.pop("object"))
        if object_ != "directory_listing":
            raise ValueError(
                f"object must match const 'directory_listing', got '{object_}'"
            )

        id = d.pop("id")

        slug = d.pop("slug")

        type_ = check_listing_type(d.pop("type"))

        name = d.pop("name")

        summary = d.pop("summary")

        description = d.pop("description")

        publisher = DirectoryListingPublisher.from_dict(d.pop("publisher"))

        countries_served = cast(list[str], d.pop("countries_served"))

        industries = []
        _industries = d.pop("industries")
        for industries_item_data in _industries:
            industries_item = check_industry(industries_item_data)

            industries.append(industries_item)

        compatibility = []
        _compatibility = d.pop("compatibility")
        for compatibility_item_data in _compatibility:
            compatibility_item = DirectoryCompatibility.from_dict(
                compatibility_item_data
            )

            compatibility.append(compatibility_item)

        api_scopes_declared = cast(list[str], d.pop("api_scopes_declared"))

        data_categories_declared = []
        _data_categories_declared = d.pop("data_categories_declared")
        for data_categories_declared_item_data in _data_categories_declared:
            data_categories_declared_item = check_data_category(
                data_categories_declared_item_data
            )

            data_categories_declared.append(data_categories_declared_item)

        hosting = DirectoryListingHosting.from_dict(d.pop("hosting"))

        pricing = DirectoryListingPricing.from_dict(d.pop("pricing"))

        support = DirectoryListingSupport.from_dict(d.pop("support"))

        listing_basis = check_directory_listing_listing_basis(d.pop("listing_basis"))

        published_at = datetime.datetime.fromisoformat(d.pop("published_at"))

        certification = DirectoryListingCertification.from_dict(d.pop("certification"))

        marks = DirectoryListingMarks.from_dict(d.pop("marks"))

        directory_listing = cls(
            object_=object_,
            id=id,
            slug=slug,
            type_=type_,
            name=name,
            summary=summary,
            description=description,
            publisher=publisher,
            countries_served=countries_served,
            industries=industries,
            compatibility=compatibility,
            api_scopes_declared=api_scopes_declared,
            data_categories_declared=data_categories_declared,
            hosting=hosting,
            pricing=pricing,
            support=support,
            listing_basis=listing_basis,
            published_at=published_at,
            certification=certification,
            marks=marks,
        )

        return directory_listing
