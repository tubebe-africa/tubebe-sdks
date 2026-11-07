# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.capability import Capability
from ...models.directory_listing_list import DirectoryListingList
from ...models.industry import Industry
from ...models.listing_type import ListingType
from ...models.pricing_basis import PricingBasis
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    type_: ListingType | Unset = UNSET,
    country: str | Unset = UNSET,
    capability: Capability | Unset = UNSET,
    industry: Industry | Unset = UNSET,
    pricing_basis: PricingBasis | Unset = UNSET,
    q: str | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(tubebe_version, Unset):
        headers["Tubebe-Version"] = tubebe_version

    params: dict[str, Any] = {}

    json_type_: str | Unset = UNSET
    if not isinstance(type_, Unset):
        json_type_ = type_

    params["type"] = json_type_

    params["country"] = country

    json_capability: str | Unset = UNSET
    if not isinstance(capability, Unset):
        json_capability = capability

    params["capability"] = json_capability

    json_industry: str | Unset = UNSET
    if not isinstance(industry, Unset):
        json_industry = industry

    params["industry"] = json_industry

    json_pricing_basis: str | Unset = UNSET
    if not isinstance(pricing_basis, Unset):
        json_pricing_basis = pricing_basis

    params["pricing_basis"] = json_pricing_basis

    params["q"] = q

    params["limit"] = limit

    params["cursor"] = cursor

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/directory/listings",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> DirectoryListingList | None:
    if response.status_code == 200:
        response_200 = DirectoryListingList.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[DirectoryListingList]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    type_: ListingType | Unset = UNSET,
    country: str | Unset = UNSET,
    capability: Capability | Unset = UNSET,
    industry: Industry | Unset = UNSET,
    pricing_basis: PricingBasis | Unset = UNSET,
    q: str | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[DirectoryListingList]:
    """The Partner Directory: published listings (public projection)

     Publicly eligible listings only (the publication predicate, migration 0191: certified for the exact
    revision, DS-323), as the allowlisted public projection: no contacts, organisation IDs, drafts or
    review reasons. Sorted by name, then ID: no ownership, popularity or sponsorship factor. Public
    reads write no per-call audit row (hourly counts instead). While partner_directory_public_enabled is
    off this operation answers 404 exactly as an unknown path (text, not a problem), before any
    authentication or database call.

    Args:
        type_ (ListingType | Unset): The kind of listing. Which types an organisation may create
            follows its partner roles.
        country (str | Unset):
        capability (Capability | Unset): A Tubebe capability a solution works with. `traceability`
            is lots, consignments, compliance credentials and cold chain.
        industry (Industry | Unset): An industry a solution serves. `horticulture` is fresh
            produce, flowers and their exporters and pack houses; `agriculture` is farming and other
            agricultural trade.
        pricing_basis (PricingBasis | Unset):
        q (str | Unset):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DirectoryListingList]
    """

    kwargs = _get_kwargs(
        type_=type_,
        country=country,
        capability=capability,
        industry=industry,
        pricing_basis=pricing_basis,
        q=q,
        limit=limit,
        cursor=cursor,
        tubebe_version=tubebe_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    type_: ListingType | Unset = UNSET,
    country: str | Unset = UNSET,
    capability: Capability | Unset = UNSET,
    industry: Industry | Unset = UNSET,
    pricing_basis: PricingBasis | Unset = UNSET,
    q: str | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> DirectoryListingList | None:
    """The Partner Directory: published listings (public projection)

     Publicly eligible listings only (the publication predicate, migration 0191: certified for the exact
    revision, DS-323), as the allowlisted public projection: no contacts, organisation IDs, drafts or
    review reasons. Sorted by name, then ID: no ownership, popularity or sponsorship factor. Public
    reads write no per-call audit row (hourly counts instead). While partner_directory_public_enabled is
    off this operation answers 404 exactly as an unknown path (text, not a problem), before any
    authentication or database call.

    Args:
        type_ (ListingType | Unset): The kind of listing. Which types an organisation may create
            follows its partner roles.
        country (str | Unset):
        capability (Capability | Unset): A Tubebe capability a solution works with. `traceability`
            is lots, consignments, compliance credentials and cold chain.
        industry (Industry | Unset): An industry a solution serves. `horticulture` is fresh
            produce, flowers and their exporters and pack houses; `agriculture` is farming and other
            agricultural trade.
        pricing_basis (PricingBasis | Unset):
        q (str | Unset):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DirectoryListingList
    """

    return sync_detailed(
        client=client,
        type_=type_,
        country=country,
        capability=capability,
        industry=industry,
        pricing_basis=pricing_basis,
        q=q,
        limit=limit,
        cursor=cursor,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    type_: ListingType | Unset = UNSET,
    country: str | Unset = UNSET,
    capability: Capability | Unset = UNSET,
    industry: Industry | Unset = UNSET,
    pricing_basis: PricingBasis | Unset = UNSET,
    q: str | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[DirectoryListingList]:
    """The Partner Directory: published listings (public projection)

     Publicly eligible listings only (the publication predicate, migration 0191: certified for the exact
    revision, DS-323), as the allowlisted public projection: no contacts, organisation IDs, drafts or
    review reasons. Sorted by name, then ID: no ownership, popularity or sponsorship factor. Public
    reads write no per-call audit row (hourly counts instead). While partner_directory_public_enabled is
    off this operation answers 404 exactly as an unknown path (text, not a problem), before any
    authentication or database call.

    Args:
        type_ (ListingType | Unset): The kind of listing. Which types an organisation may create
            follows its partner roles.
        country (str | Unset):
        capability (Capability | Unset): A Tubebe capability a solution works with. `traceability`
            is lots, consignments, compliance credentials and cold chain.
        industry (Industry | Unset): An industry a solution serves. `horticulture` is fresh
            produce, flowers and their exporters and pack houses; `agriculture` is farming and other
            agricultural trade.
        pricing_basis (PricingBasis | Unset):
        q (str | Unset):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DirectoryListingList]
    """

    kwargs = _get_kwargs(
        type_=type_,
        country=country,
        capability=capability,
        industry=industry,
        pricing_basis=pricing_basis,
        q=q,
        limit=limit,
        cursor=cursor,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    type_: ListingType | Unset = UNSET,
    country: str | Unset = UNSET,
    capability: Capability | Unset = UNSET,
    industry: Industry | Unset = UNSET,
    pricing_basis: PricingBasis | Unset = UNSET,
    q: str | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> DirectoryListingList | None:
    """The Partner Directory: published listings (public projection)

     Publicly eligible listings only (the publication predicate, migration 0191: certified for the exact
    revision, DS-323), as the allowlisted public projection: no contacts, organisation IDs, drafts or
    review reasons. Sorted by name, then ID: no ownership, popularity or sponsorship factor. Public
    reads write no per-call audit row (hourly counts instead). While partner_directory_public_enabled is
    off this operation answers 404 exactly as an unknown path (text, not a problem), before any
    authentication or database call.

    Args:
        type_ (ListingType | Unset): The kind of listing. Which types an organisation may create
            follows its partner roles.
        country (str | Unset):
        capability (Capability | Unset): A Tubebe capability a solution works with. `traceability`
            is lots, consignments, compliance credentials and cold chain.
        industry (Industry | Unset): An industry a solution serves. `horticulture` is fresh
            produce, flowers and their exporters and pack houses; `agriculture` is farming and other
            agricultural trade.
        pricing_basis (PricingBasis | Unset):
        q (str | Unset):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DirectoryListingList
    """

    return (
        await asyncio_detailed(
            client=client,
            type_=type_,
            country=country,
            capability=capability,
            industry=industry,
            pricing_basis=pricing_basis,
            q=q,
            limit=limit,
            cursor=cursor,
            tubebe_version=tubebe_version,
        )
    ).parsed
