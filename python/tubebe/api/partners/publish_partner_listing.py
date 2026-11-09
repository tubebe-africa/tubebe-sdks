# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.listing import Listing
from ...models.listing_publish import ListingPublish
from ...types import UNSET, Response, Unset


def _get_kwargs(
    listing_id: str,
    *,
    body: ListingPublish,
    idempotency_key: str | Unset = UNSET,
    if_match: str,
    tubebe_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key

    headers["If-Match"] = if_match

    if not isinstance(tubebe_version, Unset):
        headers["Tubebe-Version"] = tubebe_version

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/partner/listings/{listing_id}/publish".format(
            listing_id=quote(str(listing_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Listing | None:
    if response.status_code == 200:
        response_200 = Listing.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Listing]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    listing_id: str,
    *,
    client: AuthenticatedClient,
    body: ListingPublish,
    idempotency_key: str | Unset = UNSET,
    if_match: str,
    tubebe_version: str | Unset = UNSET,
) -> Response[Listing]:
    """Show an approved revision in the Partner Directory

     Takes the LISTING's ETag as If-Match. The revision must be an approved revision of this listing
    (after a delisting: approved since). Replaces the shown revision, which becomes superseded. Emits
    partner_listing.published. While partner_programme_enabled is off this operation answers 404 exactly
    as an unknown path (text, not a problem), before any authentication or database call.

    Args:
        listing_id (str):
        idempotency_key (str | Unset):
        if_match (str):
        tubebe_version (str | Unset):
        body (ListingPublish): Publishing accepts the Tubebe Partner Directory notice for this
            listing (agreement register gap G-g): the person publishing names the current notice
            version, and Tubebe records who accepted which version, the SHA-256 of its text, how and
            when (append-only). An earlier or unknown version is refused (422 not_current).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Listing]
    """

    kwargs = _get_kwargs(
        listing_id=listing_id,
        body=body,
        idempotency_key=idempotency_key,
        if_match=if_match,
        tubebe_version=tubebe_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    listing_id: str,
    *,
    client: AuthenticatedClient,
    body: ListingPublish,
    idempotency_key: str | Unset = UNSET,
    if_match: str,
    tubebe_version: str | Unset = UNSET,
) -> Listing | None:
    """Show an approved revision in the Partner Directory

     Takes the LISTING's ETag as If-Match. The revision must be an approved revision of this listing
    (after a delisting: approved since). Replaces the shown revision, which becomes superseded. Emits
    partner_listing.published. While partner_programme_enabled is off this operation answers 404 exactly
    as an unknown path (text, not a problem), before any authentication or database call.

    Args:
        listing_id (str):
        idempotency_key (str | Unset):
        if_match (str):
        tubebe_version (str | Unset):
        body (ListingPublish): Publishing accepts the Tubebe Partner Directory notice for this
            listing (agreement register gap G-g): the person publishing names the current notice
            version, and Tubebe records who accepted which version, the SHA-256 of its text, how and
            when (append-only). An earlier or unknown version is refused (422 not_current).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Listing
    """

    return sync_detailed(
        listing_id=listing_id,
        client=client,
        body=body,
        idempotency_key=idempotency_key,
        if_match=if_match,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    listing_id: str,
    *,
    client: AuthenticatedClient,
    body: ListingPublish,
    idempotency_key: str | Unset = UNSET,
    if_match: str,
    tubebe_version: str | Unset = UNSET,
) -> Response[Listing]:
    """Show an approved revision in the Partner Directory

     Takes the LISTING's ETag as If-Match. The revision must be an approved revision of this listing
    (after a delisting: approved since). Replaces the shown revision, which becomes superseded. Emits
    partner_listing.published. While partner_programme_enabled is off this operation answers 404 exactly
    as an unknown path (text, not a problem), before any authentication or database call.

    Args:
        listing_id (str):
        idempotency_key (str | Unset):
        if_match (str):
        tubebe_version (str | Unset):
        body (ListingPublish): Publishing accepts the Tubebe Partner Directory notice for this
            listing (agreement register gap G-g): the person publishing names the current notice
            version, and Tubebe records who accepted which version, the SHA-256 of its text, how and
            when (append-only). An earlier or unknown version is refused (422 not_current).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Listing]
    """

    kwargs = _get_kwargs(
        listing_id=listing_id,
        body=body,
        idempotency_key=idempotency_key,
        if_match=if_match,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    listing_id: str,
    *,
    client: AuthenticatedClient,
    body: ListingPublish,
    idempotency_key: str | Unset = UNSET,
    if_match: str,
    tubebe_version: str | Unset = UNSET,
) -> Listing | None:
    """Show an approved revision in the Partner Directory

     Takes the LISTING's ETag as If-Match. The revision must be an approved revision of this listing
    (after a delisting: approved since). Replaces the shown revision, which becomes superseded. Emits
    partner_listing.published. While partner_programme_enabled is off this operation answers 404 exactly
    as an unknown path (text, not a problem), before any authentication or database call.

    Args:
        listing_id (str):
        idempotency_key (str | Unset):
        if_match (str):
        tubebe_version (str | Unset):
        body (ListingPublish): Publishing accepts the Tubebe Partner Directory notice for this
            listing (agreement register gap G-g): the person publishing names the current notice
            version, and Tubebe records who accepted which version, the SHA-256 of its text, how and
            when (append-only). An earlier or unknown version is refused (422 not_current).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Listing
    """

    return (
        await asyncio_detailed(
            listing_id=listing_id,
            client=client,
            body=body,
            idempotency_key=idempotency_key,
            if_match=if_match,
            tubebe_version=tubebe_version,
        )
    ).parsed
