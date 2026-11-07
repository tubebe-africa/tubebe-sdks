# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.directory_listing import DirectoryListing
from ...types import UNSET, Response, Unset


def _get_kwargs(
    listing_ref: str,
    *,
    tubebe_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(tubebe_version, Unset):
        headers["Tubebe-Version"] = tubebe_version

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/directory/listings/{listing_ref}".format(
            listing_ref=quote(str(listing_ref), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> DirectoryListing | None:
    if response.status_code == 200:
        response_200 = DirectoryListing.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[DirectoryListing]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    listing_ref: str,
    *,
    client: AuthenticatedClient | Client,
    tubebe_version: str | Unset = UNSET,
) -> Response[DirectoryListing]:
    """One published listing (public projection), by ID or slug

     An unknown, unpublished, suspended, delisted or archived listing answers the same 404. While
    partner_directory_public_enabled is off this operation answers 404 exactly as an unknown path (text,
    not a problem), before any authentication or database call.

    Args:
        listing_ref (str):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DirectoryListing]
    """

    kwargs = _get_kwargs(
        listing_ref=listing_ref,
        tubebe_version=tubebe_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    listing_ref: str,
    *,
    client: AuthenticatedClient | Client,
    tubebe_version: str | Unset = UNSET,
) -> DirectoryListing | None:
    """One published listing (public projection), by ID or slug

     An unknown, unpublished, suspended, delisted or archived listing answers the same 404. While
    partner_directory_public_enabled is off this operation answers 404 exactly as an unknown path (text,
    not a problem), before any authentication or database call.

    Args:
        listing_ref (str):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DirectoryListing
    """

    return sync_detailed(
        listing_ref=listing_ref,
        client=client,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    listing_ref: str,
    *,
    client: AuthenticatedClient | Client,
    tubebe_version: str | Unset = UNSET,
) -> Response[DirectoryListing]:
    """One published listing (public projection), by ID or slug

     An unknown, unpublished, suspended, delisted or archived listing answers the same 404. While
    partner_directory_public_enabled is off this operation answers 404 exactly as an unknown path (text,
    not a problem), before any authentication or database call.

    Args:
        listing_ref (str):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DirectoryListing]
    """

    kwargs = _get_kwargs(
        listing_ref=listing_ref,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    listing_ref: str,
    *,
    client: AuthenticatedClient | Client,
    tubebe_version: str | Unset = UNSET,
) -> DirectoryListing | None:
    """One published listing (public projection), by ID or slug

     An unknown, unpublished, suspended, delisted or archived listing answers the same 404. While
    partner_directory_public_enabled is off this operation answers 404 exactly as an unknown path (text,
    not a problem), before any authentication or database call.

    Args:
        listing_ref (str):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DirectoryListing
    """

    return (
        await asyncio_detailed(
            listing_ref=listing_ref,
            client=client,
            tubebe_version=tubebe_version,
        )
    ).parsed
