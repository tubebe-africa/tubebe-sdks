# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.listing_content import ListingContent
from ...models.listing_revision import ListingRevision
from ...types import UNSET, Response, Unset


def _get_kwargs(
    listing_id: str,
    revision_id: str,
    *,
    body: ListingContent,
    if_match: str,
    tubebe_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["If-Match"] = if_match

    if not isinstance(tubebe_version, Unset):
        headers["Tubebe-Version"] = tubebe_version

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/partner/listings/{listing_id}/revisions/{revision_id}".format(
            listing_id=quote(str(listing_id), safe=""),
            revision_id=quote(str(revision_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/merge-patch+json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ListingRevision | None:
    if response.status_code == 200:
        response_200 = ListingRevision.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ListingRevision]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    listing_id: str,
    revision_id: str,
    *,
    client: AuthenticatedClient,
    body: ListingContent,
    if_match: str,
    tubebe_version: str | Unset = UNSET,
) -> Response[ListingRevision]:
    """Edit a draft revision's content (a JSON merge patch; draft only)

     Takes the REVISION's ETag as If-Match. A submitted revision is immutable (409 invalid_transition).
    While partner_programme_enabled is off this operation answers 404 exactly as an unknown path (text,
    not a problem), before any authentication or database call.

    Args:
        listing_id (str):
        revision_id (str):
        if_match (str):
        tubebe_version (str | Unset):
        body (ListingContent): The reviewable content of a revision. Optional while a draft;
            submitting needs slug, name, summary, description, countries_served, industries, pricing
            and support_url. Immutable from submit (content_digest).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListingRevision]
    """

    kwargs = _get_kwargs(
        listing_id=listing_id,
        revision_id=revision_id,
        body=body,
        if_match=if_match,
        tubebe_version=tubebe_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    listing_id: str,
    revision_id: str,
    *,
    client: AuthenticatedClient,
    body: ListingContent,
    if_match: str,
    tubebe_version: str | Unset = UNSET,
) -> ListingRevision | None:
    """Edit a draft revision's content (a JSON merge patch; draft only)

     Takes the REVISION's ETag as If-Match. A submitted revision is immutable (409 invalid_transition).
    While partner_programme_enabled is off this operation answers 404 exactly as an unknown path (text,
    not a problem), before any authentication or database call.

    Args:
        listing_id (str):
        revision_id (str):
        if_match (str):
        tubebe_version (str | Unset):
        body (ListingContent): The reviewable content of a revision. Optional while a draft;
            submitting needs slug, name, summary, description, countries_served, industries, pricing
            and support_url. Immutable from submit (content_digest).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListingRevision
    """

    return sync_detailed(
        listing_id=listing_id,
        revision_id=revision_id,
        client=client,
        body=body,
        if_match=if_match,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    listing_id: str,
    revision_id: str,
    *,
    client: AuthenticatedClient,
    body: ListingContent,
    if_match: str,
    tubebe_version: str | Unset = UNSET,
) -> Response[ListingRevision]:
    """Edit a draft revision's content (a JSON merge patch; draft only)

     Takes the REVISION's ETag as If-Match. A submitted revision is immutable (409 invalid_transition).
    While partner_programme_enabled is off this operation answers 404 exactly as an unknown path (text,
    not a problem), before any authentication or database call.

    Args:
        listing_id (str):
        revision_id (str):
        if_match (str):
        tubebe_version (str | Unset):
        body (ListingContent): The reviewable content of a revision. Optional while a draft;
            submitting needs slug, name, summary, description, countries_served, industries, pricing
            and support_url. Immutable from submit (content_digest).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListingRevision]
    """

    kwargs = _get_kwargs(
        listing_id=listing_id,
        revision_id=revision_id,
        body=body,
        if_match=if_match,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    listing_id: str,
    revision_id: str,
    *,
    client: AuthenticatedClient,
    body: ListingContent,
    if_match: str,
    tubebe_version: str | Unset = UNSET,
) -> ListingRevision | None:
    """Edit a draft revision's content (a JSON merge patch; draft only)

     Takes the REVISION's ETag as If-Match. A submitted revision is immutable (409 invalid_transition).
    While partner_programme_enabled is off this operation answers 404 exactly as an unknown path (text,
    not a problem), before any authentication or database call.

    Args:
        listing_id (str):
        revision_id (str):
        if_match (str):
        tubebe_version (str | Unset):
        body (ListingContent): The reviewable content of a revision. Optional while a draft;
            submitting needs slug, name, summary, description, countries_served, industries, pricing
            and support_url. Immutable from submit (content_digest).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListingRevision
    """

    return (
        await asyncio_detailed(
            listing_id=listing_id,
            revision_id=revision_id,
            client=client,
            body=body,
            if_match=if_match,
            tubebe_version=tubebe_version,
        )
    ).parsed
